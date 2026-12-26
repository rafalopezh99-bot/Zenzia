import Link from "next/link";
import { createClient } from "@/lib/supabase/server";
import { createCourse } from "@/lib/actions/courses";
import { Card, PageHeader, PrimaryButton, Badge } from "@/components/ui";
import { CourseFields } from "@/components/cursos/CourseFields";
import { courseState, courseStateLabel, kindLabel, type CourseRow } from "@/lib/courses";

// Cursos: cada curso tiene tipo, fechas y plazas. Los alumnos se apuntan al
// darlos de alta (Alumnos → nuevo), desde su ficha o desde la ficha del curso.
// Solo los alumnos activos ocupan plaza.
export default async function CursosPage() {
  const supabase = await createClient();
  const { data } = await supabase
    .from("courses")
    .select("id, name, kind, seats, start_date, end_date, enrollment_open, show_on_web, active, course_students(status)")
    .order("start_date", { ascending: true, nullsFirst: false })
    .order("created_at", { ascending: false });
  const list = (data ?? []) as (CourseRow & { course_students: { status: string }[] })[];
  const groups = [
    { key: "proximo", title: "Próximos (matrícula)" },
    { key: "en_curso", title: "En curso" },
    { key: "finalizado", title: "Finalizados" },
    { key: "archivado", title: "Archivados" },
  ] as const;

  return (
    <div>
      <PageHeader moduleHeader title="Cursos" />

      {list.length === 0 && (
        <p className="mb-4 max-w-2xl text-sm text-slate">
          Crea aquí los cursos de la academia (intensivos, de larga duración…) con sus plazas. Después, al dar de alta a un alumno, elige su curso y las plazas
          libres bajan solas, también en la web.
        </p>
      )}

      <div className="mb-8 grid gap-4 md:grid-cols-2 xl:grid-cols-3">
        {groups.map((g) => {
          const items = list.filter((c) => courseState(c) === g.key);
          if (!items.length) return null;
          return (
            <div key={g.key} className="contents">
              <h2 className="col-span-full mt-2 text-sm font-semibold uppercase tracking-wide text-slate">{g.title}</h2>
              {items.map((c) => {
                const taken = c.course_students.filter((s) => s.status === "activo").length;
                const free = Math.max(0, c.seats - taken);
                const pct = c.seats ? Math.min(100, Math.round((taken / c.seats) * 100)) : 100;
                const live = c.active && c.enrollment_open && c.show_on_web && g.key !== "finalizado";
                return (
                  <Link key={c.id} href={`/cursos/${c.id}`} className="rounded-2xl border border-line bg-surface p-5 transition hover:border-brand">
                    <div className="mb-1 text-xs font-semibold uppercase tracking-wide text-slate">{kindLabel(c.kind)}</div>
                    <div className="text-base font-semibold text-ink">{c.name}</div>
                    <div className="mt-1 text-xs text-slate">{courseStateLabel(c)}</div>
                    <div className="mt-4 flex items-center justify-between text-sm">
                      <span className="text-ink">
                        {taken} / {c.seats} alumnos
                      </span>
                      <Badge tone={free === 0 ? "red" : free <= 3 ? "amber" : "green"}>{free === 0 ? "Completo" : `${free} libres`}</Badge>
                    </div>
                    <div className="mt-2 h-2 overflow-hidden rounded-full bg-paper-deep">
                      <div className="h-full rounded-full bg-brand" style={{ width: `${pct}%` }} />
                    </div>
                    <div className="mt-3 text-xs text-slate">{live ? "● Se muestra en la web" : c.enrollment_open ? "No se muestra en la web" : "Matrícula cerrada"}</div>
                  </Link>
                );
              })}
            </div>
          );
        })}
      </div>

      <Card className="max-w-3xl">
        <h2 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate">Nuevo curso</h2>
        <form action={createCourse} className="grid gap-3 text-sm sm:grid-cols-2">
          <CourseFields />
          <div>
            <PrimaryButton>Crear curso</PrimaryButton>
          </div>
        </form>
      </Card>
    </div>
  );
}
