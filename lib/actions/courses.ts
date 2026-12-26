"use server";

import { createClient } from "@/lib/supabase/server";
import { getCurrentCompanyId } from "@/lib/company";
import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";

// Módulo Cursos: cursos con plazas y alumnos apuntados. La web pública lee las
// plazas libres de app/api/cursos/<company_id> (función public_courses).

const str = (f: FormData, k: string) => String(f.get(k) ?? "").trim();
const seats = (f: FormData) => Math.max(0, Math.min(10000, parseInt(str(f, "seats"), 10) || 0));

export async function createCourse(formData: FormData) {
  const companyId = await getCurrentCompanyId();
  const name = str(formData, "name").slice(0, 120);
  if (!name) return;
  const supabase = await createClient();
  const { data, error } = await supabase
    .from("courses")
    .insert({ company_id: companyId, name, seats: seats(formData), description: str(formData, "description").slice(0, 400) || null, show_on_web: formData.get("show_on_web") === "on" })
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
    .update({
      name,
      seats: seats(formData),
      description: str(formData, "description").slice(0, 400) || null,
      show_on_web: formData.get("show_on_web") === "on",
      active: formData.get("active") === "on",
    })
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

export async function addStudent(formData: FormData) {
  const companyId = await getCurrentCompanyId();
  const course = str(formData, "course_id");
  const contact = str(formData, "contact_id");
  if (!course || !contact) return;
  const supabase = await createClient();
  const { error } = await supabase
    .from("course_students")
    .upsert({ course_id: course, contact_id: contact, company_id: companyId }, { onConflict: "course_id,contact_id", ignoreDuplicates: true });
  if (error) throw new Error(error.message);
  revalidatePath(`/cursos/${course}`);
  revalidatePath("/cursos");
}

export async function removeStudent(formData: FormData) {
  const course = str(formData, "course_id");
  const contact = str(formData, "contact_id");
  const supabase = await createClient();
  const { error } = await supabase.from("course_students").delete().eq("course_id", course).eq("contact_id", contact);
  if (error) throw new Error(error.message);
  revalidatePath(`/cursos/${course}`);
  revalidatePath("/cursos");
}
