// Módulo Cursos: tipos de curso y estado según fechas (compartido por las
// páginas del panel). Las plazas libres solo cuentan alumnos "activo".

export const COURSE_KINDS = [
  { key: "intensivo", label: "Intensivo" },
  { key: "larga_duracion", label: "Larga duración" },
  { key: "otro", label: "Otro" },
] as const;

export const kindLabel = (k: string | null) => COURSE_KINDS.find((x) => x.key === k)?.label ?? "Curso";

export type CourseRow = {
  id: string;
  name: string;
  kind: string;
  seats: number;
  start_date: string | null;
  end_date: string | null;
  enrollment_open: boolean;
  show_on_web: boolean;
  active: boolean;
};

const today = () => new Date().toISOString().slice(0, 10);
export const fmtDate = (d: string | null) =>
  d ? new Date(d + "T12:00:00").toLocaleDateString("es-ES", { day: "numeric", month: "short", year: "numeric" }) : "";

// "proximo" (aún no ha empezado), "en_curso", "finalizado" o "archivado".
export function courseState(c: Pick<CourseRow, "start_date" | "end_date" | "active">) {
  if (!c.active) return "archivado" as const;
  const t = today();
  if (c.end_date && c.end_date < t) return "finalizado" as const;
  if (c.start_date && c.start_date > t) return "proximo" as const;
  return "en_curso" as const;
}

export function courseStateLabel(c: Pick<CourseRow, "start_date" | "end_date" | "active">) {
  const s = courseState(c);
  if (s === "proximo") return `Empieza el ${fmtDate(c.start_date)}`;
  if (s === "en_curso") return c.end_date ? `En curso · hasta el ${fmtDate(c.end_date)}` : "En curso";
  if (s === "finalizado") return "Finalizado";
  return "Archivado";
}

// Cursos en los que se puede apuntar a alguien: activos y sin terminar.
export const isEnrollable = (c: Pick<CourseRow, "start_date" | "end_date" | "active">) =>
  ["proximo", "en_curso"].includes(courseState(c));
