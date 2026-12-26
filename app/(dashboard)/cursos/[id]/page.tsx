import Link from "next/link";
import { notFound } from "next/navigation";
import { createClient } from "@/lib/supabase/server";
import { updateCourse, deleteCourse, addStudent, dropStudent, removeStudent } from "@/lib/actions/courses";
import { Card, PageHeader, Select, PrimaryButton, GhostButton, Badge, ghostLinkClass } from "@/components/ui";
import { CourseFields } from "@/components/cursos/CourseFields";
import { courseStateLabel, kindLabel, fmtDate } from "@/lib/courses";

const label = "mb-1 block text-xs font-semibold uppercase tracking-wide text-slate";

export default async function CursoPage(props: { params: Promise<{ id: string }> }) {
  const { id } = await props.params;
  const supabase = await createClient();
  const [{ data: c }, { data: enrolled }, { data: contacts }] = await Promise.all([
    supabase.from("courses").select("*").eq("id", id).maybeSingle(),
    supabase.from("course_students").select("contact_id, status, joined_on, contacts(full_name, phone, email)").eq("course_id", id).order("joined_on"),
    supabase.from("contacts").select("id, full_name").eq("status", "active").order("full_name").limit(2000),
  ]);
  if (!c) notFound();
  const all = (enrolled ?? []) as unknown as { contact_id: string; status: string; joined_on: string; contacts: { full_name: string; phone: string | null; email: string | null } | null }[];
  const students = all.filter((s) => s.status === "activo");
  const bajas = all.filter((s) => s.status === "baja");
  const inCourse = new Set(students.map((s) => s.contact_id));
  const free = Math.max(0, c.seats - students.length);

  return (
    <div>
      <PageHeader
        moduleHeader
        title={c.name}
        action={
          <Link href="/cursos" className={ghostLinkClass}>
            ← Cursos
          </Link>
        }
      />

      <div className="mb-6 flex flex-wrap items-center gap-3 text-sm">
        <Badge tone={free === 0 ? "red" : free <= 3 ? "amber" : "green"}>
          {free === 0 ? "Completo" : `${free} plaza${free === 1 ? "" : "s"} libre${free === 1 ? "" : "s"}`}
        </Badge>
        <span className="text-slate">
          {kindLabel(c.kind)} · {courseStateLabel(c)} · {students.length} de {c.seats} plazas ocupadas
          {c.active && c.enrollment_open && c.show_on_web ? " · se muestra en la web" : !c.enrollment_open ? " · matrícula cerrada" : ""}
        </span>
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        <Card>
          <h2 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate">Alumnos apuntados</h2>
          <form action={addStudent} className="mb-4 flex gap-2">
            <input type="hidden" name="course_id" value={c.id} />
            <Select name="contact_id" required defaultValue="" className="flex-1">
              <option value="" disabled>
                {free === 0 ? "Curso completo" : "Elige un alumno…"}
              </option>
              {(contacts ?? [])
                .filter((x) => !inCourse.has(x.id) && !bajas.some((b) => b.contact_id === x.id))
                .map((x) => (
                  <option key={x.id} value={x.id}>
                    {x.full_name}
                  </option>
                ))}
            </Select>
            <PrimaryButton disabled={free === 0}>Apuntar</PrimaryButton>
          </form>
          <p className="mb-3 text-xs text-slate">
            ¿No está en la lista? Créalo primero en{" "}
            <Link href="/contactos" className="underline">
              Alumnos
            </Link>
            .
          </p>
          {students.length === 0 ? (
            <p className="text-sm text-slate">Aún no hay alumnos en este curso.</p>
          ) : (
            <ul className="divide-y divide-line">
              {students.map((s) => (
                <li key={s.contact_id} className="flex items-center justify-between gap-3 py-2 text-sm">
                  <Link href={`/contactos/${s.contact_id}`} className="text-ink hover:text-brand">
                    {s.contacts?.full_name ?? "—"}
                    <span className="ml-2 text-xs text-slate">desde el {fmtDate(s.joined_on)}</span>
                  </Link>
                  <span className="flex gap-1">
                    <form action={dropStudent}>
                      <input type="hidden" name="course_id" value={c.id} />
                      <input type="hidden" name="contact_id" value={s.contact_id} />
                      <GhostButton title="Deja el curso: libera la plaza y queda en el historial">Dar de baja</GhostButton>
                    </form>
                    <form action={removeStudent}>
                      <input type="hidden" name="course_id" value={c.id} />
                      <input type="hidden" name="contact_id" value={s.contact_id} />
                      <GhostButton title="Apuntado por error: se borra sin dejar rastro">Quitar</GhostButton>
                    </form>
                  </span>
                </li>
              ))}
            </ul>
          )}
          {bajas.length > 0 && (
            <div className="mt-5 border-t border-line pt-4">
              <div className="mb-2 text-xs font-semibold uppercase tracking-wide text-slate">Bajas ({bajas.length})</div>
              <ul className="space-y-1 text-sm text-slate">
                {bajas.map((s) => (
                  <li key={s.contact_id} className="flex items-center justify-between gap-2">
                    <Link href={`/contactos/${s.contact_id}`} className="hover:text-brand">
                      {s.contacts?.full_name ?? "—"}
                    </Link>
                    {free > 0 && (
                      <form action={addStudent}>
                        <input type="hidden" name="course_id" value={c.id} />
                        <input type="hidden" name="contact_id" value={s.contact_id} />
                        <GhostButton>Volver a apuntar</GhostButton>
                      </form>
                    )}
                  </li>
                ))}
              </ul>
            </div>
          )}
        </Card>

        <Card>
          <h2 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate">Datos del curso</h2>
          <form action={updateCourse} className="grid gap-3 text-sm sm:grid-cols-2">
            <input type="hidden" name="id" value={c.id} />
            <CourseFields c={c} />
            <label className="flex items-center gap-2 text-sm text-ink sm:col-span-2">
              <input type="checkbox" name="active" defaultChecked={c.active} /> Curso activo (desmárcalo para archivarlo)
            </label>
            <div>
              <PrimaryButton>Guardar</PrimaryButton>
            </div>
          </form>
          <form action={deleteCourse} className="mt-6 border-t border-line pt-4">
            <input type="hidden" name="id" value={c.id} />
            <GhostButton>Borrar curso</GhostButton>
            <span className="ml-2 text-xs text-slate">Los alumnos no se borran, solo se quitan de este curso.</span>
          </form>
        </Card>
      </div>
    </div>
  );
}
