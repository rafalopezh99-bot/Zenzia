import { createClient } from "@/lib/supabase/server";
import Link from "next/link";
import { PageHeader, primaryButtonClass, tableWrap, tableEl, theadEl, thEl, tdEl, trEl } from "@/components/ui";
import { getStage, CHANNEL_LABEL } from "@/lib/pipeline";
import { getCurrentCompanyProfile } from "@/lib/company";
import { getTerminology, showsAgencyPipeline, showsAcademiaFields, isConsultaVertical } from "@/lib/terminology";
import { PLAN_LIMITS } from "@/lib/plans";
import { updateContactStageInline, deleteContact, unenrollContact } from "@/lib/actions/contacts";
import StageSelect from "@/components/StageSelect";
import DeleteContactButton from "@/components/DeleteContactButton";
import UnenrollContactButton from "@/components/UnenrollContactButton";
import { whatsappUrl } from "@/lib/whatsapp";
import { appLocalParts, formatAppTime } from "@/lib/timezone";

const contactIconLinkClass =
  "inline-flex h-7 w-7 items-center justify-center rounded-full border border-line transition hover:border-brand";

function WhatsAppIcon() {
  return (
    <svg viewBox="0 0 24 24" width="15" height="15" fill="#25D366" aria-hidden="true">
      <path d="M12.04 2c-5.46 0-9.91 4.45-9.91 9.91 0 1.75.46 3.45 1.32 4.95L2 22l5.25-1.38c1.45.79 3.08 1.21 4.79 1.21 5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0 0 12.04 2m.01 1.67c2.2 0 4.26.86 5.82 2.42a8.19 8.19 0 0 1 2.41 5.82c0 4.54-3.7 8.23-8.24 8.23-1.48 0-2.93-.39-4.19-1.15l-.3-.17-3.12.82.83-3.04-.2-.32a8.18 8.18 0 0 1-1.26-4.37c0-4.54 3.7-8.24 8.25-8.24M8.53 6.9c-.16 0-.42.06-.64.31s-.85.83-.85 2.02.87 2.35.99 2.51c.12.16 1.7 2.63 4.19 3.63 2.07.83 2.49.67 2.94.63.45-.04 1.45-.59 1.65-1.16.2-.57.2-1.06.14-1.16-.06-.1-.22-.16-.46-.28-.24-.12-1.45-.71-1.67-.79-.22-.08-.39-.12-.55.12-.16.24-.63.79-.77.95-.14.16-.28.18-.52.06-.24-.12-1.02-.38-1.94-1.2-.72-.64-1.2-1.43-1.35-1.67-.14-.24-.02-.37.11-.49.11-.11.24-.28.36-.42.12-.14.16-.24.24-.4.08-.16.04-.3-.02-.42-.06-.12-.55-1.33-.76-1.82-.2-.48-.4-.42-.55-.42h-.47Z" />
    </svg>
  );
}

function EmailIcon() {
  return (
    <svg viewBox="0 0 16 16" width="14" height="14" fill="#EA4335" aria-hidden="true">
      <path d="M0 4a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H2a2 2 0 0 1-2-2V4Zm2-1a1 1 0 0 0-1 1v.217l7 4.2 7-4.2V4a1 1 0 0 0-1-1H2Zm13 2.383-4.708 2.825L15 11.105V5.383Zm-.034 6.876-5.64-3.471L8 9.583l-1.326-.795-5.64 3.47A1 1 0 0 0 2 13h12a1 1 0 0 0 .966-.741ZM1 11.105l4.708-2.897L1 5.383v5.722Z" />
    </svg>
  );
}

export default async function ContactosPage(props: { searchParams: Promise<{ q?: string; curso?: string }> }) {
  const searchParams = await props.searchParams;
  const supabase = await createClient();
  const { vertical, plan } = await getCurrentCompanyProfile();
  const terms = getTerminology(vertical);
  // El pipeline de ventas (etapa, tipo de negocio, enlace de demo) es una
  // herramienta de RL Digital Studios para captar clientes nuevos — no
  // tiene sentido para una empresa real gestionando sus propios contactos.
  const showPipeline = showsAgencyPipeline(vertical);
  const showAcademia = showsAcademiaFields(vertical);

  const consulta = isConsultaVertical(vertical);
  // Buscador por nombre o teléfono (solo sectores de consulta). Se quitan
  // los caracteres que romperían el filtro .or() de Supabase.
  const q = (searchParams.q ?? "").replace(/[,()%*]/g, " ").trim();

  let query = supabase
    .from("contacts")
    .select("id, full_name, status, custom_fields, contact_number, created_at, phone, email")
    .eq("status", "active")
    .order("created_at", { ascending: false });
  if (consulta && q) query = query.or(`full_name.ilike.%${q}%,phone.ilike.%${q}%`);
  const { data: allContacts } = await query;

  // Módulo Cursos: curso(s) activos de cada alumno y filtro ?curso=<id>.
  const { companyId } = await getCurrentCompanyProfile();
  const { data: cursosMod } = await supabase.from("company_modules").select("module_key").eq("company_id", companyId).eq("module_key", "cursos").eq("enabled", true).maybeSingle();
  const courseList = cursosMod ? ((await supabase.from("courses").select("id, name").eq("active", true).order("start_date", { nullsFirst: false })).data ?? []) : [];
  const coursesByContact = new Map<string, string[]>();
  if (cursosMod) {
    const { data: enr } = await supabase.from("course_students").select("contact_id, course_id, courses(name)").eq("status", "activo");
    for (const e of (enr ?? []) as unknown as { contact_id: string; course_id: string; courses: { name: string } | null }[]) {
      if (searchParams.curso && e.course_id !== searchParams.curso) continue;
      coursesByContact.set(e.contact_id, [...(coursesByContact.get(e.contact_id) ?? []), e.courses?.name ?? ""]);
    }
  }
  const contacts = searchParams.curso ? (allContacts ?? []).filter((c) => coursesByContact.has(c.id)) : allContacts;

  if (consulta) {
    // Contador del límite mensual del plan junto al botón de alta.
    const limit = PLAN_LIMITS[plan].contacts;
    const { count: used } = limit
      ? await supabase.from("contacts").select("id", { count: "exact", head: true })
      : { count: null };

    // Próxima cita de cada cliente (la primera que llega de cada uno).
    const { data: nextAppointments } = await supabase
      .from("appointments")
      .select("id, contact_id, starts_at")
      .eq("status", "scheduled")
      .gte("starts_at", new Date().toISOString())
      .order("starts_at", { ascending: true });
    const nextByContact = new Map<string, { id: string; starts_at: string }>();
    for (const a of nextAppointments ?? []) {
      if (!nextByContact.has(a.contact_id)) nextByContact.set(a.contact_id, a);
    }
    const pad = (n: number) => String(n).padStart(2, "0");
    const actionBase =
      "inline-flex min-h-11 items-center justify-center gap-1 rounded-lg border bg-surface px-1.5 py-1 text-center text-xs leading-tight sm:min-h-9 sm:gap-1.5 sm:px-3";
    const actionClass = `${actionBase} border-line font-semibold text-brand transition hover:border-brand`;
    const disabledClass = `${actionBase} border-dashed border-line text-slate`;

    return (
      <div>
        <PageHeader moduleHeader
          title={terms.contacts}
          action={
            <div className="flex items-center gap-3">
              {limit !== null && (
                <span className="text-xs text-slate">
                  {used ?? 0}/{limit} clientes
                </span>
              )}
              <Link href="/contactos/importar" className="text-sm font-medium text-slate hover:text-brand">
                Importar
              </Link>
              <Link href="/contactos/nuevo" className={primaryButtonClass}>
                {terms.newContact}
              </Link>
            </div>
          }
        />

        <form className="mb-4 max-w-sm">
          <input
            name="q"
            defaultValue={searchParams.q ?? ""}
            placeholder="Buscar por nombre o teléfono"
            className="w-full rounded-xl border border-line bg-surface px-3 py-2 text-sm text-ink outline-none focus:border-brand"
          />
        </form>

        <ul className="space-y-3">
          {(contacts ?? []).map((c: any) => {
            const whatsapp = whatsappUrl(c.phone);
            const next = nextByContact.get(c.id);
            const nextParts = next ? appLocalParts(next.starts_at) : null;
            return (
              <li key={c.id} className="rounded-2xl border border-line bg-surface p-4">
                <div className="flex items-start justify-between gap-3">
                  <div className="min-w-0">
                    <Link href={`/contactos/${c.id}`} className="block truncate font-semibold text-ink hover:text-brand">
                      {c.full_name}
                    </Link>
                    {c.phone ? (
                      <a href={`tel:${c.phone}`} className="text-sm text-slate hover:text-brand">
                        {c.phone}
                      </a>
                    ) : (
                      <span className="text-sm text-slate">Sin teléfono</span>
                    )}
                  </div>
                  <DeleteContactButton contactId={c.id} contactName={c.full_name} deleteContact={deleteContact} />
                </div>
                <div className="mt-3 grid grid-cols-3 gap-1.5 sm:flex sm:flex-wrap">
                  {whatsapp ? (
                    <a href={whatsapp} target="_blank" rel="noopener noreferrer" className={actionClass}>
                      <WhatsAppIcon /> WhatsApp
                    </a>
                  ) : (
                    <span className={disabledClass}>Sin WhatsApp</span>
                  )}
                  {next && nextParts ? (
                    <Link
                      href={`/citas?view=day&day=${nextParts.year}-${pad(nextParts.month)}-${pad(nextParts.day)}&cita=${next.id}`}
                      className={actionClass}
                    >
                      Próxima cita {pad(nextParts.day)}/{pad(nextParts.month)}, {formatAppTime(next.starts_at)}
                    </Link>
                  ) : (
                    <span className={disabledClass}>Sin próxima cita</span>
                  )}
                  {c.email ? (
                    <a href={`mailto:${c.email}`} className={actionClass}>
                      <EmailIcon /> Email
                    </a>
                  ) : (
                    <span className={disabledClass}>Sin email</span>
                  )}
                </div>
              </li>
            );
          })}
          {(contacts ?? []).length === 0 && (
            <li className="rounded-2xl border border-line bg-surface p-4 text-center text-sm text-slate">
              {q ? "Ningún cliente coincide con la búsqueda." : "Todavía no tienes clientes."}
            </li>
          )}
        </ul>
      </div>
    );
  }

  return (
    <div>
      <PageHeader
        title={terms.contacts}
        action={
          <Link href="/contactos/nuevo" className={primaryButtonClass}>
            {terms.newContact}
          </Link>
        }
      />

      {/* En móvil la tabla completa no cabe y obliga a hacer scroll lateral
          para ver nada útil: de ID/Nombre/Tipo de negocio/Etapa para abajo,
          el resto de columnas solo se muestran a partir de "sm" (escritorio). */}
      {courseList.length > 0 && (
        <div className="mb-4 flex flex-wrap gap-2 text-sm">
          {[{ id: "", name: "Todos" }, ...courseList].map((c) => {
            const on = (searchParams.curso ?? "") === c.id;
            return (
              <Link
                key={c.id || "todos"}
                href={c.id ? `/contactos?curso=${c.id}` : "/contactos"}
                className={`rounded-full border px-3 py-1 ${on ? "border-brand bg-brand text-white" : "border-line text-slate hover:border-brand hover:text-brand"}`}
              >
                {c.name}
              </Link>
            );
          })}
        </div>
      )}

      <div className={tableWrap}>
        <table className={tableEl}>
          <thead className={theadEl}>
            <tr>
              <th className={thEl}>ID</th>
              <th className={thEl}>Nombre</th>
              {!showAcademia && <th className={`${thEl} hidden sm:table-cell`}>Contacto</th>}
              {showAcademia && (
                <>
                  <th className={`${thEl} hidden sm:table-cell`}>Curso</th>
                  <th className={`${thEl} hidden sm:table-cell`}>Asignaturas</th>
                  <th className={`${thEl} hidden sm:table-cell`}>Pago</th>
                  <th className={`${thEl} hidden sm:table-cell`}>{cursosMod ? "Provincia" : "Pueblo"}</th>
                </>
              )}
              {!showAcademia && <th className={`${thEl} hidden sm:table-cell`}>Alta</th>}
              {showPipeline && (
                <>
                  <th className={thEl}>Tipo de negocio</th>
                  <th className={`${thEl} hidden sm:table-cell`}>Contactado por</th>
                  <th className={thEl}>Etapa</th>
                  <th className={`${thEl} hidden sm:table-cell`}>Demo</th>
                </>
              )}
              <th className={thEl}>Acciones</th>
            </tr>
          </thead>
          <tbody>
            {(contacts ?? []).map((c: any) => {
              const stage = getStage(c.custom_fields);
              const demoUrl: string = c.custom_fields?.demo_url ?? "";
              const contactedVia: string = c.custom_fields?.contacted_via ?? "";
              const curso: string = coursesByContact.get(c.id)?.join(", ") || (c.custom_fields?.curso ?? "");
              const subjectList: string[] = c.custom_fields?.subjects ?? [];
              const whatsappDigits: string = (c.phone ?? "").replace(/[^\d]/g, "");
              return (
                <tr key={c.id} className={trEl}>
                  <td className={tdEl}>
                    <span className="text-slate/70">#{c.contact_number ?? "—"}</span>
                  </td>
                  <td className={tdEl}>
                    <Link href={`/contactos/${c.id}`} className="text-ink hover:text-brand">
                      {c.full_name}
                    </Link>
                  </td>
                  {!showAcademia && (
                    <td className={`${tdEl} hidden sm:table-cell`}>
                      <div className="flex items-center gap-1.5">
                        {c.phone && (
                          <a
                            href={`https://wa.me/${whatsappDigits}`}
                            target="_blank"
                            rel="noopener noreferrer"
                            title="WhatsApp"
                            className={contactIconLinkClass}
                          >
                            <WhatsAppIcon />
                          </a>
                        )}
                        {c.email && (
                          <a href={`mailto:${c.email}`} title="Email" className={contactIconLinkClass}>
                            <EmailIcon />
                          </a>
                        )}
                        {!c.phone && !c.email && <span className="text-slate/50">—</span>}
                      </div>
                    </td>
                  )}
                  {showAcademia && (
                    <>
                      <td className={`${tdEl} hidden sm:table-cell`}>
                        {curso || <span className="text-slate/50">—</span>}
                      </td>
                      <td className={`${tdEl} hidden sm:table-cell`}>
                        {subjectList.length ? subjectList.join(", ") : <span className="text-slate/50">—</span>}
                      </td>
                      <td className={`${tdEl} hidden sm:table-cell`}>
                        {c.custom_fields?.billing_frequency ? (
                          <span className="capitalize">{c.custom_fields.billing_frequency}</span>
                        ) : (
                          <span className="text-slate/50">—</span>
                        )}
                      </td>
                      <td className={`${tdEl} hidden sm:table-cell`}>
                        {(cursosMod ? c.custom_fields?.province : c.custom_fields?.pueblo) || <span className="text-slate/50">—</span>}
                      </td>
                    </>
                  )}
                  {!showAcademia && (
                    <td className={`${tdEl} hidden sm:table-cell`}>
                      {c.created_at
                        ? new Date(c.created_at).toLocaleDateString("es-ES", { timeZone: "Europe/Madrid" })
                        : "—"}
                    </td>
                  )}
                  {showPipeline && (
                    <>
                      <td className={tdEl}>
                        {c.custom_fields?.business_type || <span className="text-slate/50">—</span>}
                      </td>
                      <td className={`${tdEl} hidden sm:table-cell`}>
                        {contactedVia ? (
                          CHANNEL_LABEL[contactedVia as keyof typeof CHANNEL_LABEL] ?? contactedVia
                        ) : (
                          <span className="text-slate/50">—</span>
                        )}
                      </td>
                      <td className={tdEl}>
                        <StageSelect contactId={c.id} stage={stage} updateStage={updateContactStageInline} />
                      </td>
                      <td className={`${tdEl} hidden sm:table-cell`}>
                        {demoUrl ? (
                          <a
                            href={demoUrl}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="text-brand hover:underline"
                          >
                            Ver demo →
                          </a>
                        ) : (
                          <span className="text-slate/50">—</span>
                        )}
                      </td>
                    </>
                  )}
                  <td className={tdEl}>
                    <div className="flex items-center gap-1.5">
                      {showAcademia && (
                        <UnenrollContactButton
                          contactId={c.id}
                          contactName={c.full_name}
                          unenrollContact={unenrollContact}
                        />
                      )}
                      <DeleteContactButton contactId={c.id} contactName={c.full_name} deleteContact={deleteContact} />
                    </div>
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
}
