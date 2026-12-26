"use server";

import { createClient } from "@/lib/supabase/server";
import { assertWithinLimit } from "@/lib/plans";
import { getCurrentCompanyId, getCurrentCompanyProfile } from "@/lib/company";
import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";
import { enrollInCourse } from "@/lib/actions/courses";

export async function createContact(formData: FormData) {
  await assertWithinLimit((await getCurrentCompanyProfile()).plan, "contacts");
  const companyId = await getCurrentCompanyId();
  const supabase = await createClient();

  const full_name = String(formData.get("full_name") ?? "").trim();
  if (!full_name) throw new Error("El nombre es obligatorio");

  const demo_url = String(formData.get("demo_url") ?? "").trim();
  const business_type = String(formData.get("business_type") ?? "").trim();
  const instagram_handle = String(formData.get("instagram_handle") ?? "")
    .trim()
    .replace(/^@/, "");
  const contacted_via = String(formData.get("contacted_via") ?? "").trim();
  const stage = String(formData.get("stage") ?? "").trim();
  const curso = String(formData.get("curso") ?? "").trim();
  const bono_type_id = String(formData.get("bono_type_id") ?? "").trim();
  // Pueblo del alumno (vertical academia): no hace falta factura, solo
  // saber de dónde son.
  const pueblo = String(formData.get("pueblo") ?? "").trim();
  // Datos de facturación del cliente: para poder emitir factura/presupuesto
  // en PDF con sus datos fiscales sin tener que pedirlos cada vez.
  const tax_id = String(formData.get("tax_id") ?? "").trim();
  const billing_address = String(formData.get("billing_address") ?? "").trim();
  const postal_code = String(formData.get("postal_code") ?? "").trim();
  const province = String(formData.get("province") ?? "").trim();
  const country = String(formData.get("country") ?? "").trim();
  const billing_frequency = String(formData.get("billing_frequency") ?? "").trim();
  // Casillas de asignatura: pueden llegar 0, 1 o varias con el mismo name.
  const subjects = formData
    .getAll("subjects")
    .map((s) => String(s).trim())
    .filter(Boolean);
  if (subjects.length > 7) throw new Error("Como máximo se pueden elegir 7 asignaturas");

  const custom_fields: Record<string, unknown> = {};
  if (demo_url) custom_fields.demo_url = demo_url;
  if (business_type) custom_fields.business_type = business_type;
  if (instagram_handle) custom_fields.instagram_handle = instagram_handle;
  if (contacted_via) custom_fields.contacted_via = contacted_via;
  // La etapa se elige ya al dar de alta — antes quedaba fija en "nuevo
  // lead" hasta que alguien entraba a la ficha a cambiarla a mano.
  if (stage) custom_fields.pipeline_stage = stage;
  if (curso) custom_fields.curso = curso;
  if (subjects.length) custom_fields.subjects = subjects;
  if (pueblo) custom_fields.pueblo = pueblo;
  if (tax_id) custom_fields.tax_id = tax_id;
  if (billing_address) custom_fields.billing_address = billing_address;
  if (postal_code) custom_fields.postal_code = postal_code;
  if (province) custom_fields.province = province;
  if (country) custom_fields.country = country;
  if (billing_frequency) custom_fields.billing_frequency = billing_frequency;

  // Módulo Cursos: curso al que se apunta (se comprueba antes que haya plaza).
  const course_id = String(formData.get("course_id") ?? "").trim();
  if (course_id) {
    const [{ data: course }, { count }] = await Promise.all([
      supabase.from("courses").select("name, seats").eq("id", course_id).single(),
      supabase.from("course_students").select("contact_id", { count: "exact", head: true }).eq("course_id", course_id).eq("status", "activo"),
    ]);
    if (!course) throw new Error("Curso no encontrado");
    if ((count ?? 0) >= course.seats) throw new Error(`El curso «${course.name}» está completo. Amplía sus plazas en Cursos o elige otro.`);
  }

  const { data: contact, error } = await supabase
    .from("contacts")
    .insert({
      company_id: companyId,
      full_name,
      phone: String(formData.get("phone") ?? "") || null,
      email: String(formData.get("email") ?? "") || null,
      birth_date: String(formData.get("birth_date") ?? "") || null,
      status: "active",
      custom_fields,
    })
    .select("id")
    .single();
  if (error) throw new Error(error.message);
  if (course_id && contact) await enrollInCourse(course_id, contact.id);

  // Si se ha elegido un bono al dar de alta (vertical academia), se activa
  // ya con sus horas listas para consumir — mismo efecto que crearlo a mano
  // después desde /bonos, pero sin ese paso extra. Al quedar enlazado a la
  // tarifa (bono_type_id) entra también en el cobro recurrente: se genera
  // ya la primera factura pendiente de este periodo, y el ciclo diario se
  // encargará de las siguientes mientras el bono siga activo.
  if (bono_type_id && contact) {
    const { data: bonoType } = await supabase
      .from("bono_types")
      .select("name, sessions")
      .eq("id", bono_type_id)
      .single();

    if (bonoType) {
      const { data: pkg, error: packageError } = await supabase
        .from("packages")
        .insert({
          contact_id: contact.id,
          name: bonoType.name,
          total_sessions: bonoType.sessions,
          bono_type_id,
        })
        .select("id")
        .single();
      if (packageError) throw new Error(packageError.message);

      if (pkg) {
        const { error: invoiceError } = await supabase.rpc("generate_invoice_for_package", {
          p_package_id: pkg.id,
        });
        if (invoiceError) throw new Error(invoiceError.message);
      }
    }
  }

  revalidatePath("/contactos");
  revalidatePath("/bonos");
  revalidatePath("/facturacion");
  if (course_id) revalidatePath("/cursos");
  redirect("/contactos");
}

// Usada tanto por "dar de baja" como por "eliminar": para de generar
// clases nuevas (desactiva sus horarios recurrentes, si tiene) y borra las
// que ya estaban puestas en el calendario pero todavía no han pasado. Las
// clases ya dadas se dejan tal cual — son historial, no algo que "quitar
// del calendario".
async function clearFutureClasses(supabase: Awaited<ReturnType<typeof createClient>>, contactId: string) {
  await supabase.from("class_schedules").update({ active: false }).eq("contact_id", contactId);

  const { error } = await supabase
    .from("appointments")
    .delete()
    .eq("contact_id", contactId)
    .gte("starts_at", new Date().toISOString());
  if (error) throw new Error(error.message);
}

function revalidateCalendars() {
  revalidatePath("/citas");
  revalidatePath("/citas/calendario");
  revalidatePath("/citas/lista");
  revalidatePath("/citas/semana");
}

// "Dar de baja": el alumno deja las clases (se le desactiva el horario
// recurrente y se le quitan del calendario las que ya estaban generadas a
// futuro), pero sigue apareciendo en /contactos — a diferencia de
// "eliminar", esto no lo archiva. Para cuando la baja es de las clases,
// no del alumno como contacto (ficha, historial de facturación...).
export async function unenrollContact(contactId: string) {
  const supabase = await createClient();
  await clearFutureClasses(supabase, contactId);
  revalidateCalendars();
}

// Elimina un contacto DE LA LISTA sin borrar la fila de verdad: pone
// status="inactive" y /contactos deja de mostrarlo (ver el filtro
// .eq("status", "active") en esa página). Un contacto real casi siempre
// tiene facturas, presupuestos, citas o bonos enganchados — borrarlo de la
// tabla de verdad los dejaría huérfanos o haría fallar el borrado. Con este
// archivado la ficha y su historial de facturación se conservan intactos
// por si hace falta consultarlos más adelante. También le quita del
// calendario las clases futuras, igual que "dar de baja" — un contacto
// eliminado no debería seguir generando clases nuevas ni aparecer en citas
// que ya no se van a dar.
export async function deleteContact(contactId: string) {
  const supabase = await createClient();
  await clearFutureClasses(supabase, contactId);

  const { error } = await supabase.from("contacts").update({ status: "inactive" }).eq("id", contactId);
  if (error) throw new Error(error.message);

  revalidatePath("/contactos");
  revalidateCalendars();
}

// Cambia solo la etapa del pipeline, para el desplegable en línea del
// listado de contactos (Rafa quería poder mover la etapa sin entrar en la
// ficha de cada contacto). No redirige: la fila ya está en /contactos,
// revalidar el path basta para que la tabla refleje el cambio.
export async function updateContactStageInline(contactId: string, stage: string) {
  const supabase = await createClient();
  const { data: contact } = await supabase
    .from("contacts")
    .select("custom_fields")
    .eq("id", contactId)
    .single();

  const custom_fields = { ...(contact?.custom_fields ?? {}), pipeline_stage: stage };
  const { error } = await supabase.from("contacts").update({ custom_fields }).eq("id", contactId);
  if (error) throw new Error(error.message);

  revalidatePath("/contactos");
}

// Guarda toda la ficha del contacto de una vez: nombre/teléfono/email
// (columnas reales) y el resto de campos libres del pipeline
// (business_type, instagram_handle, contacted_via, pipeline_stage,
// demo_url), que van en custom_fields. Antes había una acción y un botón
// "Guardar" distinto por cada bloque de la ficha; ahora todo vive en un
// único <form> con un único botón al final, y al terminar vuelve al
// listado de contactos en vez de quedarse en la misma ficha.
export async function updateContact(contactId: string, formData: FormData) {
  const full_name = String(formData.get("full_name") ?? "").trim();
  if (!full_name) throw new Error("El nombre es obligatorio");
  const phone = String(formData.get("phone") ?? "").trim();
  const email = String(formData.get("email") ?? "").trim();

  const supabase = await createClient();
  const { data: existing } = await supabase
    .from("contacts")
    .select("custom_fields")
    .eq("id", contactId)
    .single();

  // Se parte de lo que ya había en custom_fields y solo se sobreescriben
  // los campos que trae este formulario: la ficha cambia según el vertical
  // (agencia, academia, consulta) y no debe borrar lo que no enseña.
  const custom_fields: Record<string, unknown> = { ...(existing?.custom_fields ?? {}) };
  const FIELDS = [
    "business_type",
    "instagram_handle",
    "contacted_via",
    "demo_url",
    "pueblo",
    "tax_id",
    "billing_address",
    "postal_code",
    "province",
    "country",
    "billing_frequency",
  ];
  for (const key of FIELDS) {
    if (formData.has(key)) custom_fields[key] = String(formData.get(key) ?? "").trim();
  }
  if (typeof custom_fields.instagram_handle === "string") {
    custom_fields.instagram_handle = custom_fields.instagram_handle.replace(/^@/, "");
  }
  const stage = String(formData.get("stage") ?? "").trim();
  if (stage) custom_fields.pipeline_stage = stage;

  const update: Record<string, unknown> = { full_name, phone: phone || null, email: email || null, custom_fields };
  if (formData.has("birth_date")) update.birth_date = String(formData.get("birth_date") ?? "") || null;

  const { error } = await supabase
    .from("contacts")
    .update(update)
    .eq("id", contactId);
  if (error) throw new Error(error.message);

  revalidatePath(`/contactos/${contactId}`);
  revalidatePath("/contactos");
  redirect("/contactos");
}

// Nota de historial ligada a un contacto concreto. El id del contacto se
// pasa con .bind(null, contactId) al usar esta acción como form action.
export async function addActivity(contactId: string, formData: FormData) {
  const companyId = await getCurrentCompanyId();
  const supabase = await createClient();

  const content = String(formData.get("content") ?? "").trim();
  if (!content) return;

  const { error } = await supabase.from("activities").insert({
    company_id: companyId,
    contact_id: contactId,
    type: "note",
    content,
  });
  if (error) throw new Error(error.message);

  revalidatePath(`/contactos/${contactId}`);
  redirect(`/contactos/${contactId}`);
}
