import { Input, Select } from "@/components/ui";
import { COURSE_KINDS, type CourseRow } from "@/lib/courses";

const label = "mb-1 block text-xs font-semibold uppercase tracking-wide text-slate";

// Campos de un curso (alta y edición).
export function CourseFields({ c }: { c?: Partial<CourseRow> & { description?: string | null } }) {
  return (
    <>
      <div className="sm:col-span-2">
        <label className={label}>Nombre del curso</label>
        <Input name="name" defaultValue={c?.name} placeholder="Intensivo PT Andalucía 2027" required className="w-full" />
      </div>
      <div>
        <label className={label}>Tipo</label>
        <Select name="kind" defaultValue={c?.kind ?? "intensivo"} className="w-full">
          {COURSE_KINDS.map((k) => (
            <option key={k.key} value={k.key}>
              {k.label}
            </option>
          ))}
        </Select>
      </div>
      <div>
        <label className={label}>Plazas</label>
        <Input name="seats" type="number" min={0} defaultValue={c?.seats} placeholder="20" required className="w-full" />
      </div>
      <div>
        <label className={label}>Empieza</label>
        <Input name="start_date" type="date" defaultValue={c?.start_date ?? ""} className="w-full" />
      </div>
      <div>
        <label className={label}>Termina (opcional)</label>
        <Input name="end_date" type="date" defaultValue={c?.end_date ?? ""} className="w-full" />
      </div>
      <div className="sm:col-span-2">
        <label className={label}>Descripción corta (sale en la web)</label>
        <Input name="description" defaultValue={c?.description ?? ""} placeholder="Online, de enero a junio" className="w-full" />
      </div>
      <label className="flex items-start gap-2 text-sm text-ink sm:col-span-2">
        <input type="checkbox" name="enrollment_open" defaultChecked={c?.enrollment_open ?? true} className="mt-1" />
        <span>
          <b>Matrícula abierta</b>
          <span className="block text-xs text-slate">Desmárcalo si el curso ya está en marcha y no admite alumnos nuevos: deja de salir en la web.</span>
        </span>
      </label>
      <label className="flex items-start gap-2 text-sm text-ink sm:col-span-2">
        <input type="checkbox" name="show_on_web" defaultChecked={c?.show_on_web ?? true} className="mt-1" />
        <span>
          <b>Mostrar en la web</b>
          <span className="block text-xs text-slate">Con la matrícula abierta, la web enseña las plazas que quedan.</span>
        </span>
      </label>
    </>
  );
}
