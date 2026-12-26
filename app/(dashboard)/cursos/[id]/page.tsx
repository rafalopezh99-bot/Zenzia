import Link from "next/link";
import { notFound } from "next/navigation";
import { createClient } from "@/lib/supabase/server";
import { updateCourse, deleteCourse, addStudent, removeStudent } from "@/lib/actions/courses";
import { Card, PageHeader, Input, Select, PrimaryButton, GhostButton, Badge, ghostLinkClass } from "@/components/ui";

const label = "mb-1 block text-xs font-semibold uppercase tracking-wide text-slate";

export default async function CursoPage(props: { params: Promise<{ id: string }> }) {
  const { id } = await props.params;
  const supabase = await createClient();
  const [{ data: c }, { data: enrolled }, { data: contacts }] = await Promise.all([
    supabase.from("courses").select("*").eq("id", id).maybeSingle(),
    supabase.from("course_students").select("contact_id, created_at, contacts(full_name, phone, email)").eq("course_id", id).order("created_at"),
    supabase.from("contacts").select("id, full_name").eq("status", "active").order("full_name").limit(2000),
  ]);
  if (!c) notFound();
  const students = (enrolled ?? []) as unknown as { contact_id: string; contacts: { full_name: string; phone: string | null; email: string | null } | null }[];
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
          {students.length} de {c.seats} plazas ocupadas{c.show_on_web && c.active ? " · se muestra en la web" : ""}
        </span>
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        <Card>
          <h2 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate">Alumnos apuntados</h2>
          <form action={addStudent} className="mb-4 flex gap-2">
            <input type="hidden" name="course_id" value={c.id} />
            <Select name="contact_id" required defaultValue="" className="flex-1">
              <option value="" disabled>
                Elige un alumno…
              </option>
              {(contacts ?? [])
                .filter((x) => !inCourse.has(x.id))
                .map((x) => (
                  <option key={x.id} value={x.id}>
                    {x.full_name}
                  </option>
                ))}
            </Select>
            <PrimaryButton>Apuntar</PrimaryButton>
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
                    <span className="ml-2 text-xs text-slate">{s.contacts?.phone ?? s.contacts?.email ?? ""}</span>
                  </Link>
                  <form action={removeStudent}>
                    <input type="hidden" name="course_id" value={c.id} />
                    <input type="hidden" name="contact_id" value={s.contact_id} />
                    <GhostButton>Quitar</GhostButton>
                  </form>
                </li>
              ))}
            </ul>
          )}
        </Card>

        <Card>
          <h2 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate">Datos del curso</h2>
          <form action={updateCourse} className="grid gap-3 text-sm">
            <input type="hidden" name="id" value={c.id} />
            <div>
              <label className={label}>Nombre</label>
              <Input name="name" defaultValue={c.name} required />
            </div>
            <div>
              <label className={label}>Plazas</label>
              <Input name="seats" type="number" min={0} defaultValue={c.seats} required />
            </div>
            <div>
              <label className={label}>Descripción corta (sale en la web)</label>
              <Input name="description" defaultValue={c.description ?? ""} />
            </div>
            <label className="flex items-center gap-2 text-ink">
              <input type="checkbox" name="show_on_web" defaultChecked={c.show_on_web} /> Mostrar en la web
            </label>
            <label className="flex items-center gap-2 text-ink">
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
