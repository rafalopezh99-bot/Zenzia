import { toCsv } from "@/lib/csv";

// Plantilla para importar contactos (se abre directamente en Excel).
export function GET() {
  const csv = toCsv([
    ["Nombre", "Teléfono", "Email", "Instagram", "Tipo de negocio", "Canal", "Etapa", "Notas"],
    ["Ana García", "600123456", "", "", "Centro de estética", "WhatsApp", "Contactado", "Le interesa la web"],
    ["Peluquería Sol", "", "", "@peluqueriasol", "Peluquería", "Instagram", "No contesta", ""],
  ]);
  return new Response(csv, {
    headers: {
      "Content-Type": "text/csv; charset=utf-8",
      "Content-Disposition": 'attachment; filename="plantilla-contactos.csv"',
    },
  });
}
