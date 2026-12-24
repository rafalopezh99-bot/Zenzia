"use server";

import { redirect } from "next/navigation";
import { revalidatePath } from "next/cache";
import { createClient } from "@/lib/supabase/server";
import { getCurrentCompanyProfile } from "@/lib/company";
import { PLAN_LIMITS } from "@/lib/plans";
import { parseCsv } from "@/lib/csv";
import { excelSerialToIso, parseXlsx } from "@/lib/xlsx";
import { CONTACT_CHANNELS, PIPELINE_STAGES, STAGE_LABEL, type ContactChannel, type PipelineStage } from "@/lib/pipeline";

// Columnas reconocidas (cabeceras en minúscula y sin acentos).
const FIELDS: Record<string, string[]> = {
  full_name: ["nombre", "nombre y apellidos", "nombre completo", "name", "cliente", "paciente", "contacto"],
  phone: ["telefono", "movil", "tel", "phone", "celular", "whatsapp", "numero"],
  email: ["email", "correo", "e-mail", "mail"],
  address: ["direccion", "domicilio", "address"],
  birth_date: ["fecha de nacimiento", "nacimiento", "fecha nacimiento", "birth date", "birthday"],
  tax_id: ["dni", "nif", "dni/nif", "documento", "cif", "dni / cif"],
  instagram: ["instagram", "usuario de instagram", "ig", "@"],
  business_type: ["tipo de negocio", "negocio", "sector", "actividad"],
  channel: ["por donde", "canal", "contactado por", "contactado a traves de", "via", "origen"],
  stage: ["etapa", "estado", "fase"],
  notes: ["notas", "nota", "comentarios", "observaciones"],
};
const norm = (s: string) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").trim();

function toIsoDate(v: string): string | null {
  const m = v.trim().match(/^(\d{1,2})[\/\-.](\d{1,2})[\/\-.](\d{2,4})$/);
  if (m) {
    const y = m[3].length === 2 ? `19${m[3]}` : m[3];
    return `${y}-${m[2].padStart(2, "0")}-${m[1].padStart(2, "0")}`;
  }
  if (/^\d{4}-\d{2}-\d{2}/.test(v.trim())) return v.trim().slice(0, 10);
  return /^\d+(\.\d+)?$/.test(v.trim()) ? excelSerialToIso(v) : null;
}

// "WhatsApp", "wasap", "IG"... → clave del canal (lib/pipeline.ts).
function toChannel(v: string): ContactChannel | null {
  const n = norm(v);
  if (!n) return null;
  if (/whats|wasa|wsp|^wa$/.test(n)) return "whatsapp";
  if (/insta|^ig$/.test(n)) return "instagram";
  if (/gmail|correo|mail/.test(n)) return "gmail";
  if (/face|^fb$/.test(n)) return "facebook";
  if (/presencial|en persona/.test(n)) return "presencial";
  return (CONTACT_CHANNELS as readonly string[]).includes(n) ? (n as ContactChannel) : "otro";
}

// "Contactado", "No contesta"... (etiqueta o clave) → etapa del pipeline.
function toStage(v: string): PipelineStage | null {
  const n = norm(v).replace(/\s+/g, "_");
  if (!n) return null;
  return PIPELINE_STAGES.find((s) => s === n || norm(STAGE_LABEL[s]).replace(/\s+/g, "_") === n) ?? null;
}

const digits = (s: string | null | undefined) => (s ?? "").replace(/\D/g, "").slice(-9);
const handle = (s: string) =>
  s
    .trim()
    .replace(/^https?:\/\/(www\.)?instagram\.com\//i, "")
    .replace(/^@/, "")
    .replace(/[/?#].*$/, "")
    .toLowerCase();

const back = (msg: string) => redirect(`/contactos/importar?error=${encodeURIComponent(msg)}`);

// Importa contactos desde un Excel (.xlsx) o un CSV. Salta los que ya están
// (mismo teléfono, email o Instagram) y los repetidos dentro del archivo.
// En el plan Gratis cuentan para su límite total de clientes.
export async function importContacts(formData: FormData) {
  const file = formData.get("file") as File | null;
  if (!file || file.size === 0) return back("Elige un archivo Excel o CSV");
  if (file.size > 10 * 1024 * 1024) return back("El archivo es demasiado grande (máximo 10 MB)");

  const buf = Buffer.from(await file.arrayBuffer());
  const isZip = buf.length > 4 && buf.readUInt32LE(0) === 0x04034b50;
  if (/\.xls$/i.test(file.name) && !isZip) return back("Ese es el formato antiguo de Excel (.xls). Guárdalo como .xlsx y vuelve a subirlo.");
  let rows: string[][] = [];
  let readError = "";
  try {
    rows = isZip ? parseXlsx(buf) : parseCsv(buf.toString("utf8"));
  } catch (e) {
    readError = e instanceof Error ? e.message : "No he podido leer el archivo";
  }
  if (readError) return back(readError);
  if (rows.length < 2) return back("El archivo está vacío");

  const header = rows[0].map(norm);
  const idx = Object.fromEntries(Object.keys(FIELDS).map((k) => [k, header.findIndex((h) => FIELDS[k].includes(h))]));
  if (idx.full_name < 0) return back("No encuentro la columna Nombre");

  const { companyId, plan } = await getCurrentCompanyProfile();
  const supabase = await createClient();

  // Lo que ya hay, para no duplicar.
  // Supabase devuelve como mucho 1.000 filas por consulta: se pide por páginas.
  const existing: { phone: string | null; email: string | null; custom_fields: unknown }[] = [];
  for (let from = 0; from < 50000; from += 1000) {
    const { data } = await supabase.from("contacts").select("phone, email, custom_fields").order("created_at").range(from, from + 999);
    existing.push(...(data ?? []));
    if ((data ?? []).length < 1000) break;
  }
  const seenPhones = new Set(existing.map((c) => digits(c.phone)).filter((d) => d.length >= 6));
  const seenEmails = new Set(existing.map((c) => (c.email ?? "").toLowerCase()).filter(Boolean));
  const seenIg = new Set(
    existing.map((c) => handle(String((c.custom_fields as Record<string, unknown> | null)?.instagram_handle ?? ""))).filter(Boolean)
  );

  const get = (r: string[], k: string) => (idx[k] >= 0 ? (r[idx[k]] ?? "").trim() : "");
  let skipped = 0;
  const notes: (string | null)[] = [];
  const records = [];
  for (const r of rows.slice(1, 2001)) {
    const full_name = get(r, "full_name");
    if (!full_name) continue;
    const phone = get(r, "phone");
    const email = get(r, "email").toLowerCase();
    const ig = handle(get(r, "instagram"));
    const d = digits(phone);
    if ((d.length >= 6 && seenPhones.has(d)) || (email && seenEmails.has(email)) || (ig && seenIg.has(ig))) {
      skipped++;
      continue;
    }
    if (d.length >= 6) seenPhones.add(d);
    if (email) seenEmails.add(email);
    if (ig) seenIg.add(ig);

    const custom_fields: Record<string, unknown> = { imported: true };
    if (get(r, "address")) custom_fields.billing_address = get(r, "address");
    if (get(r, "tax_id")) custom_fields.tax_id = get(r, "tax_id");
    if (ig) custom_fields.instagram_handle = ig;
    if (get(r, "business_type")) custom_fields.business_type = get(r, "business_type");
    const channel = toChannel(get(r, "channel")) ?? (ig && !phone ? "instagram" : null);
    if (channel) custom_fields.contacted_via = channel;
    const stage = toStage(get(r, "stage"));
    if (stage) custom_fields.pipeline_stage = stage;

    records.push({
      company_id: companyId,
      full_name: full_name.slice(0, 200),
      phone: phone || null,
      email: email || null,
      birth_date: toIsoDate(get(r, "birth_date")),
      status: "active",
      custom_fields,
    });
    notes.push(get(r, "notes") || null);
  }
  if (!records.length) {
    return back(skipped ? `Todos los contactos del archivo (${skipped}) ya estaban en Zenzia.` : "No hay ninguna fila con nombre");
  }

  const limit = PLAN_LIMITS[plan].contacts;
  if (limit !== null && existing.length + records.length > limit) {
    return back(`Tu plan permite ${limit} clientes y ya tienes ${existing.length}. Mejora tu plan para importar más.`);
  }

  const { data: inserted, error } = await supabase.from("contacts").insert(records).select("id");
  if (error) return back(error.message);

  // La columna Notas va al historial de cada contacto.
  const activities = (inserted ?? [])
    .map((c, i) => ({ company_id: companyId, contact_id: c.id as string, type: "note", content: notes[i] }))
    .filter((a) => a.content);
  if (activities.length) await supabase.from("activities").insert(activities);

  revalidatePath("/contactos");
  redirect(`/contactos/importar?ok=${records.length}${skipped ? `&skipped=${skipped}` : ""}`);
}

