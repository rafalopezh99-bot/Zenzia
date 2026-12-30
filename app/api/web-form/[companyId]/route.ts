import { NextResponse } from "next/server";
import { CORS, UUID_RE } from "@/lib/shopPublic";
import { createAdminClient } from "@/lib/supabase/admin";
import { sendEmail, escapeHtml } from "@/lib/messaging";

const SITE_URL = process.env.NEXT_PUBLIC_SITE_URL ?? "https://app.zenzia.es";
const s = (v: unknown, max: number) => (typeof v === "string" ? v.trim().slice(0, max) : "");

// Formulario de contacto/reserva de las webs de clientes. Guarda la solicitud en
// Notificaciones del panel (función public_web_request), avisa por correo al
// negocio y, si hay email, confirma la recepción a la persona que lo envía.
export async function POST(req: Request, props: { params: Promise<{ companyId: string }> }) {
  const { companyId } = await props.params;
  if (!UUID_RE.test(companyId)) return NextResponse.json({ ok: false }, { status: 404, headers: CORS });

  let body: Record<string, unknown>;
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ ok: false }, { status: 400, headers: CORS });
  }
  if (s(body.website, 200)) return NextResponse.json({ ok: true }, { headers: CORS }); // honeypot

  const nombre = s(body.nombre, 120);
  const email = s(body.email, 160);
  const telefono = s(body.telefono, 40);
  const interes = s(body.interes, 200);
  const mensaje = s(body.mensaje, 1000);
  if (!nombre || (!email && !telefono)) return NextResponse.json({ ok: false }, { status: 400, headers: CORS });

  const db = createAdminClient();
  const { data: saved } = await db.rpc("public_web_request", {
    p_company: companyId,
    p_full_name: nombre,
    p_email: email,
    p_phone: telefono,
    p_message: ["Web", interes && `Me interesa: ${interes}`, mensaje].filter(Boolean).join(" · "),
  });
  if (!saved) return NextResponse.json({ ok: false }, { status: 400, headers: CORS });

  const { data: co } = await db.from("companies").select("name, email").eq("id", companyId).single();
  const negocio = co?.name ?? "";
  const filas = [
    ["Nombre", nombre],
    ["Teléfono", telefono],
    ["Email", email],
    ["Le interesa", interes],
    ["Mensaje", mensaje],
  ].filter(([, v]) => v);

  if (co?.email) {
    await sendEmail(
      co.email,
      `Nueva solicitud desde tu web: ${nombre}${interes ? ` · ${interes}` : ""}`,
      `<p>Has recibido una nueva solicitud desde tu web.</p><table cellpadding="6" style="border-collapse:collapse">${filas
        .map(([k, v]) => `<tr><td style="color:#667"><b>${k}</b></td><td>${escapeHtml(v)}</td></tr>`)
        .join("")}</table><p>La tienes en <a href="${SITE_URL}/notificaciones">Notificaciones de tu panel</a>. Para reservarle la plaza, conviértela en contacto y apúntala al curso.</p>`,
      email || null,
    ).catch(() => false);
  }

  if (email) {
    await sendEmail(
      email,
      `Hemos recibido tu solicitud · ${negocio}`,
      `<p>Hola ${escapeHtml(nombre)},</p><p>Gracias por escribir a <b>${escapeHtml(negocio)}</b>. Hemos recibido tu solicitud${
        interes ? ` (<b>${escapeHtml(interes)}</b>)` : ""
      } y te contactaremos en breve.</p><p>Un saludo,<br>${escapeHtml(negocio)}</p>`,
      co?.email ?? null,
    ).catch(() => false);
  }

  return NextResponse.json({ ok: true }, { headers: CORS });
}

export function OPTIONS() {
  return new NextResponse(null, { status: 204, headers: CORS });
}
