import { NextResponse } from "next/server";
import { anonClient, CORS, UUID_RE } from "@/lib/shopPublic";

// Cursos públicos de una empresa (módulo "cursos"): nombre, plazas y plazas
// libres de los cursos marcados "mostrar en la web". Nunca devuelve alumnos.
export async function GET(_req: Request, props: { params: Promise<{ companyId: string }> }) {
  const { companyId } = await props.params;
  if (!UUID_RE.test(companyId)) return NextResponse.json({ error: "No encontrado" }, { status: 404, headers: CORS });
  const { data, error } = await anonClient().rpc("public_courses", { p_company: companyId });
  if (error) return NextResponse.json({ error: "No disponible" }, { status: 500, headers: CORS });
  if (!data) return NextResponse.json({ error: "No encontrado" }, { status: 404, headers: CORS });
  return NextResponse.json(
    { courses: data },
    { headers: { ...CORS, "Cache-Control": "public, max-age=30, s-maxage=30, stale-while-revalidate=120" } },
  );
}

export function OPTIONS() {
  return new NextResponse(null, { status: 204, headers: CORS });
}
