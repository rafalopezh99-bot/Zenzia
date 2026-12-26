import Link from "next/link";
import { createClient } from "@/lib/supabase/server";
import { createCourse } from "@/lib/actions/courses";
import { Card, PageHeader, Input, PrimaryButton, Badge, tableWrap, tableEl, theadEl, thEl, tdEl, trEl } from "@/components/ui";

const label = "mb-1 block text-xs font-semibold uppercase tracking-wide text-slate";

// Cursos: cada curso tiene sus plazas. Al apuntar alumnos (ficha del curso)
// bajan las plazas libres, también en la web si el curso se muestra allí.
export default async function CursosPage() {
  const supabase = await createClient();
  const { data } = await supabase
    .from("courses")
    .select("id, name, seats, show_on_web, active, course_students(count)")
    .order("active", { ascending: false })
    .order("position")
    .order("created_at", { ascending: false });
  const list = data ?? [];

  return (
    <div>
      <PageHeader moduleHeader title="Cursos" />

      <Card className="mb-6">
        <h2 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate">Nuevo curso</h2>
        <form action={createCourse} className="grid gap-3 text-sm sm:grid-cols-2 lg:grid-cols-4">
          <div className="lg:col-span-2">
            <label className={label}>Nombre del curso</label>
            <Input name="name" placeholder="Intensivo PT Andalucía 2027" required />
          </div>
          <div>
            <label className={label}>Plazas</label>
            <Input name="seats" type="number" min={0} placeholder="20" required />
          </div>
          <div className="flex items-end">
            <PrimaryButton>Crear curso</PrimaryButton>
          </div>
          <div className="lg:col-span-3">
            <label className={label}>Descripción corta (opcional, sale en la web)</label>
            <Input name="description" placeholder="Online, de enero a junio" />
          </div>
          <label className="flex items-end gap-2 pb-2 text-sm text-ink">
            <input type="checkbox" name="show_on_web" defaultChecked /> Mostrar en la web
          </label>
        </form>
      </Card>

      {list.length === 0 ? (
        <p className="text-sm text-slate">Todavía no hay cursos. Crea el primero arriba.</p>
      ) : (
        <div className={tableWrap}>
          <table className={tableEl}>
            <thead className={theadEl}>
              <tr>
                <th className={thEl}>Curso</th>
                <th className={thEl}>Alumnos</th>
                <th className={thEl}>Plazas libres</th>
                <th className={thEl}>Web</th>
              </tr>
            </thead>
            <tbody>
              {list.map((c) => {
                const taken = (c.course_students as unknown as { count: number }[])?.[0]?.count ?? 0;
                const free = Math.max(0, c.seats - taken);
                return (
                  <tr key={c.id} className={trEl}>
                    <td className={tdEl}>
                      <Link href={`/cursos/${c.id}`} className="font-medium text-ink hover:text-brand">
                        {c.name}
                      </Link>
                      {!c.active && <span className="ml-2 text-xs text-slate">(archivado)</span>}
                    </td>
                    <td className={tdEl}>
                      {taken} / {c.seats}
                    </td>
                    <td className={tdEl}>
                      <Badge tone={free === 0 ? "red" : free <= 3 ? "amber" : "green"}>{free === 0 ? "Completo" : free}</Badge>
                    </td>
                    <td className={tdEl}>{c.show_on_web && c.active ? "Sí" : "No"}</td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
