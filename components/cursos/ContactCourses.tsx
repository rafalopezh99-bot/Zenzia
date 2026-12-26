import Link from "next/link";
import { createClient } from "@/lib/supabase/server";
import { addStudent, dropStudent } from "@/lib/actions/courses";
import { Card, Select, PrimaryButton, GhostButton, Badge } from "@/components/ui";
import { courseStateLabel, isEnrollable, kindLabel, fmtDate, type CourseRow } from "@/lib/courses";

// Ficha del alumno: cursos en los que está, apuntarlo a otro y darlo de baja.
// Solo sale si la empresa tiene el módulo Cursos.
export async function ContactCourses({ contactId, companyId }: { contactId: string; companyId: string }) {
  const supabase = await createClient();
  const { data: mod } = await supabase.from("company_modules").select("module_key").eq("company_id", companyId).eq("module_key", "cursos").eq("enabled", true).maybeSingle();
  if (!mod) return null;
  const [{ data: mine }, { data: all }] = await Promise.all([
    supabase.from("course_students").select("course_id, status, joined_on, courses(id, name, kind, start_date, end_date, active)").eq("contact_id", contactId).order("joined_on", { ascending: false }),
    supabase.from("courses").select("id, name, kind, seats, start_date, end_date, enrollment_open, show_on_web, active, course_students(status)").eq("active", true).order("start_date", { nullsFirst: false }),
  ]);
  const rows = (mine ?? []) as unknown as { course_id: string; status: string; joined_on: string; courses: CourseRow }[];
  const taken = new Set(rows.filter((r) => r.status === "activo").map((r) => r.course_id));
  const options = ((all ?? []) as unknown as (CourseRow & { course_students: { status: string }[] })[])
    .filter((c) => isEnrollable(c) && !taken.has(c.id))
    .map((c) => ({ ...c, free: Math.max(0, c.seats - c.course_students.filter((s) => s.status === "activo").length) }));
  const back = `/contactos/${contactId}`;

  return (
    <Card className="mb-6">
      <h2 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate">Cursos</h2>
      {rows.length === 0 ? (
        <p className="mb-3 text-sm text-slate">No está apuntado a ningún curso.</p>
      ) : (
        <ul className="mb-4 divide-y divide-line">
          {rows.map((r) => (
            <li key={r.course_id} className="flex items-center justify-between gap-3 py-2 text-sm">
              <div>
                <Link href={`/cursos/${r.course_id}`} className="font-medium text-ink hover:text-brand">
                  {r.courses?.name}
                </Link>
                <div className="text-xs text-slate">
                  {kindLabel(r.courses?.kind)} · {r.courses ? courseStateLabel(r.courses) : ""} · apuntado el {fmtDate(r.joined_on)}
                </div>
              </div>
              {r.status === "activo" ? (
                <form action={dropStudent}>
                  <input type="hidden" name="course_id" value={r.course_id} />
                  <input type="hidden" name="contact_id" value={contactId} />
                  <GhostButton title="Deja el curso y libera su plaza">Dar de baja</GhostButton>
                </form>
              ) : (
                <Badge tone="neutral">Baja</Badge>
              )}
            </li>
          ))}
        </ul>
      )}
      {options.length > 0 && (
        <form action={addStudent} className="flex gap-2">
          <input type="hidden" name="contact_id" value={contactId} />
          <input type="hidden" name="back" value={back} />
          <Select name="course_id" required defaultValue="" className="flex-1">
            <option value="" disabled>
              Apuntar a un curso…
            </option>
            {options.map((c) => (
              <option key={c.id} value={c.id} disabled={c.free === 0}>
                {c.name} · {courseStateLabel(c)} · {c.free === 0 ? "completo" : `${c.free} libres`}
              </option>
            ))}
          </Select>
          <PrimaryButton>Apuntar</PrimaryButton>
        </form>
      )}
    </Card>
  );
}
