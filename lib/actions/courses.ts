"use server";

import { createClient } from "@/lib/supabase/server";
import { getCurrentCompanyId } from "@/lib/company";
import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";

// Módulo Cursos: cursos con plazas y alumnos apuntados. La web pública lee las
// plazas libres de app/api/cursos/<company_id> (función public_courses).

const str = (f: FormData, k: string) => String(f.get(k) ?? "").trim();
const seats = (f: FormData) => Math.max(0, Math.min(10000, parseInt(str(f, "seats"), 10) || 0));
const date = (f: FormData, k: string) => (/^\d{4}-\d{2}-\d{2}$/.test(str(f, k)) ? str(f, k) : null);
const KINDS = ["intensivo", "larga_duracion", "otro"];
const fields = (f: FormData) => ({
  name: str(f, "name").slice(0, 120),
  seats: seats(f),
  description: str(f, "description").slice(0, 400) || null,
  kind: KINDS.includes(str(f, "kind")) ? str(f, "kind") : "otro",
  start_date: date(f, "start_date"),
  end_date: date(f, "end_date"),
  show_on_web: f.get("show_on_web") === "on",
  enrollment_open: f.get("enrollment_open") === "on",
});

// Apunta a un alumno a un curso. Comprueba que el curso no esté completo
// (solo cuentan los alumnos "activo"). Si ya estuvo y se dio de baja, vuelve.
export async function enrollInCourse(courseId: string, contactId: string) {
  const companyId = await getCurrentCompanyId();
  const supabase = await createClient();
  const [{ data: c }, { count }] = await Promise.all([
    supabase.from("courses").select("seats, name").eq("id", courseId).single(),
    supabase.from("course_students").select("contact_id", { count: "exact", head: true }).eq("course_id", courseId).eq("status", "activo"),
  ]);
  if (!c) throw new Error("Curso no encontrado");
  if ((count ?? 0) >= c.seats) throw new Error(`El curso «${c.name}» está completo. Amplía las plazas del curso si quieres apuntar a más alumnos.`);
  const { error } = await supabase
    .from("course_students")
    .upsert({ course_id: courseId, contact_id: contactId, company_id: companyId, status: "activo", joined_on: new Date().toISOString().slice(0, 10) }, { onConflict: "course_id,contact_id" });
  if (error) throw new Error(error.message);
}

export async function createCourse(formData: FormData) {
  const companyId = await getCurrentCompanyId();
  const name = str(formData, "name").slice(0, 120);
  if (!name) return;
  const supabase = await createClient();
  const { data, error } = await supabase
    .from("courses")
    .insert({ company_id: companyId, ...fields(formData), name })
    .select("id")
    .single();
  if (error) throw new Error(error.message);
  revalidatePath("/cursos");
  redirect(`/cursos/${data.id}`);
}

export async function updateCourse(formData: FormData) {
  const id = str(formData, "id");
  const name = str(formData, "name").slice(0, 120);
  if (!id || !name) return;
  const supabase = await createClient();
  const { error } = await supabase
    .from("courses")
    .update({ ...fields(formData), name, active: formData.get("active") === "on" })
    .eq("id", id);
  if (error) throw new Error(error.message);
  revalidatePath("/cursos");
  revalidatePath(`/cursos/${id}`);
}

export async function deleteCourse(formData: FormData) {
  const id = str(formData, "id");
  const supabase = await createClient();
  const { error } = await supabase.from("courses").delete().eq("id", id);
  if (error) throw new Error(error.message);
  revalidatePath("/cursos");
  redirect("/cursos");
}

const back = (f: FormData) => str(f, "back");
function revalidateCourse(course: string, contact: string) {
  revalidatePath(`/cursos/${course}`);
  revalidatePath("/cursos");
  revalidatePath(`/contactos/${contact}`);
  revalidatePath("/contactos");
}

export async function addStudent(formData: FormData) {
  const course = str(formData, "course_id");
  const contact = str(formData, "contact_id");
  if (!course || !contact) return;
  await enrollInCourse(course, contact);
  revalidateCourse(course, contact);
  if (back(formData)) redirect(back(formData));
}

// Baja del curso: deja de ocupar plaza pero queda en el historial del alumno.
export async function dropStudent(formData: FormData) {
  const course = str(formData, "course_id");
  const contact = str(formData, "contact_id");
  const supabase = await createClient();
  const { error } = await supabase.from("course_students").update({ status: "baja" }).eq("course_id", course).eq("contact_id", contact);
  if (error) throw new Error(error.message);
  revalidateCourse(course, contact);
}

// Quitar del todo (apuntado por error).
export async function removeStudent(formData: FormData) {
  const course = str(formData, "course_id");
  const contact = str(formData, "contact_id");
  const supabase = await createClient();
  const { error } = await supabase.from("course_students").delete().eq("course_id", course).eq("contact_id", contact);
  if (error) throw new Error(error.message);
  revalidateCourse(course, contact);
}
