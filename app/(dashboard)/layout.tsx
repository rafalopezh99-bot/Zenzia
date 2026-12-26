import { redirect } from "next/navigation";
import Sidebar from "@/components/Sidebar";
import { getEnabledModules } from "@/lib/modules";
import { getCurrentCompanyProfile, ZENZIA_ADMIN_COMPANY_ID } from "@/lib/company";
import { createClient } from "@/lib/supabase/server";
import { headers } from "next/headers";
import { stripeEnabled } from "@/lib/stripe";
import { MODULE_CATALOG } from "@/lib/modules";
import { filterModulesByPlan, PLAN_LABEL, planAllowsNotifications, planHas } from "@/lib/plans";
import AssistantChat from "@/components/AssistantChat";

// Todo lo que cuelga de este layout depende de la sesión y de los módulos
// activados por empresa — nunca se prerenderiza estático.
export const dynamic = "force-dynamic";

export default async function DashboardLayout({ children }: { children: React.ReactNode }) {
  const profile = await getCurrentCompanyProfile();

  // Empresa recién dada de alta que todavía no pasó por el asistente de
  // configuración inicial: no hay nombre, ni vertical, ni módulos
  // decididos, así que no tiene sentido enseñar el panel todavía.
  if (!profile.onboarded) redirect("/onboarding");

  const isAdmin = profile.companyId === ZENZIA_ADMIN_COMPANY_ID;
  const webOnly = profile.plan === "web";

  // Prueba gratuita de 14 días: al terminar (o si la cuenta está desactivada)
  // solo se ve el aviso para contactar con soporte.
  const trialEnded = !!profile.trialEndsAt && new Date(profile.trialEndsAt).getTime() < Date.now();
  if (!isAdmin && (!profile.activated || trialEnded)) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-paper px-4 text-ink">
        <div className="w-full max-w-md rounded-2xl border border-line bg-surface p-8 text-center">
          <div className="text-4xl">{trialEnded && profile.activated ? "⏳" : "🔒"}</div>
          <h1 className="mt-3 text-xl font-bold">
            {trialEnded && profile.activated ? "Se te ha acabado la prueba gratuita" : "Tu cuenta no está activa"}
          </h1>
          <p className="mt-2 text-sm text-slate">
            {trialEnded && profile.activated
              ? "Tus 14 días de prueba de Zenzia han terminado. Tus datos siguen guardados: contáctanos para activar tu plan y seguir usándolo."
              : "Contacta con soporte para activar tu cuenta."}
          </p>
          <a
            href="/#contacto"
            className="mt-6 inline-block rounded-xl bg-brand px-5 py-2.5 text-sm font-bold text-white"
          >
            Ir al formulario de contacto
          </a>
          <div className="mt-4">
            <a href="/logout" className="text-xs text-slate hover:text-ink">
              Cerrar sesión
            </a>
          </div>
        </div>
      </div>
    );
  }
  const trialDaysLeft = profile.trialEndsAt
    ? Math.max(0, Math.ceil((new Date(profile.trialEndsAt).getTime() - Date.now()) / 86400000))
    : null;

  // Verificación en dos pasos: si la cuenta la tiene activada y esta sesión
  // aún no ha metido el código, al segundo paso del login.
  const { data: aal } = await (await createClient()).auth.mfa.getAuthenticatorAssuranceLevel();
  if (aal?.nextLevel === "aal2" && aal.currentLevel !== "aal2") redirect("/login/mfa");

  // Sin suscripción activa (Stripe configurado), solo se puede entrar a
  // /planes para pagar y a /perfil. La cuenta de Zenzia (admin) no paga.
  const currentPath = (await headers()).get("x-pathname") ?? "";
  // Plan Web (interno): solo "Mi web" y su galería.
  // Plan Web con "web_gestion": además, contactos/alumnos, cobros y facturación.
  const webGestion = webOnly
    ? !!(await (await createClient()).from("company_modules").select("module_key").eq("company_id", profile.companyId).eq("module_key", "web_gestion").eq("enabled", true).maybeSingle()).data
    : false;
  const webPaths = ["/mi-web", "/galeria", "/dashboard", "/perfil", ...(webGestion ? ["/contactos", "/pagos", "/facturacion", "/cursos"] : [])];
  if (webOnly && !webPaths.some((p) => currentPath.startsWith(p))) redirect("/mi-web");
  // El estado de la suscripción ya viene en el perfil: no hace falta otra consulta.
  if (stripeEnabled() && !isAdmin && !webOnly && !profile.trialEndsAt && !["/planes", "/perfil"].some((p) => currentPath.startsWith(p))) {
    if (!["active", "trialing", "past_due"].includes(profile.subscriptionStatus ?? "")) redirect("/planes?pagar=1");
  }

  // Estas consultas no dependen una de otra (solo del companyId, que ya
  // tenemos), así que se lanzan a la vez en vez de esperar a que termine
  // una para pedir la siguiente — la página tarda lo que tarda la más
  // lenta, no la suma de todas. "Solicitudes" solo existe para la empresa
  // de Rafa, así que esa consulta ni se hace para el resto.
  const supabase = await createClient();
  const [allModules, { count: notificationCount }, signupRequestCount] = await Promise.all([
    getEnabledModules(profile.companyId),
    supabase.from("notifications").select("*", { count: "exact", head: true }).eq("status", "nueva"),
    isAdmin
      ? supabase
          .from("signup_requests")
          .select("*", { count: "exact", head: true })
          .eq("status", "pendiente")
          .then((r) => r.count ?? 0)
      : Promise.resolve(0),
  ]);

  // El plan contratado recorta los módulos activados (ver lib/plans.ts).
  // Además de ocultarlos del menú, se bloquea la ruta: escribir la URL a
  // mano de algo que el plan no incluye lleva al dashboard.
  // Presupuestos (y proformas) están dentro de Facturación: sin enlace propio en el menú.
  const modules = filterModulesByPlan(allModules, profile.plan).concat(
    webGestion ? allModules.filter((m) => m.key === "facturacion" || m.key === "presupuestos" || m.key === "cursos") : [],
  );
  const menuModules = modules.filter((m) => m.key !== "presupuestos");
  const pathname = (await headers()).get("x-pathname") ?? "";
  const inPath = (href: string) => pathname === href || pathname.startsWith(`${href}/`);
  const blockedModule = MODULE_CATALOG.some((m) => inPath(m.href) && !modules.some((x) => x.key === m.key));
  const showNotifications = planAllowsNotifications(profile.plan);
  if (
    blockedModule ||
    (inPath("/notificaciones") && !showNotifications)
  )
    redirect("/dashboard");

  // Lo que su sector tendría pero su plan no incluye: sale en el menú con
  // candado y lleva a /planes (el "gusanillo" para mejorar de plan).
  // Start: menú limpio (Dashboard, Clientes, Calendario, Facturación, Perfil),
  // sin apartados con candado. En Smart solo se enseña lo que es de Pro.
  const locked = [
    ...allModules.filter((m) => !modules.includes(m) && m.key !== "presupuestos").map((m) => m.label),
    ...(showNotifications ? [] : ["Notificaciones"]),
  ];

  return (
    <div className="flex min-h-screen flex-col bg-paper text-ink sm:flex-row">
      <Sidebar
        modules={menuModules}
        notificationCount={notificationCount ?? 0}
        isAdmin={isAdmin}
        signupRequestCount={signupRequestCount}
        vertical={profile.vertical}
        showStats={profile.plan !== "start"}
        showNotifications={showNotifications}
        locked={locked}
        webOnly={webOnly}
        webGestion={webGestion}
        webCursos={webGestion && allModules.some((m) => m.key === "cursos")}
      />
      <main className="min-w-0 flex-1 overflow-x-hidden p-4 pb-28 sm:p-8">
        {trialDaysLeft !== null && !isAdmin && (
          <div className="mb-4 flex flex-wrap items-center justify-between gap-2 rounded-xl border border-line bg-paper-deep px-4 py-2 text-sm text-ink">
            <span>
              Prueba de {PLAN_LABEL[profile.plan]}: te {trialDaysLeft === 1 ? "queda 1 día" : `quedan ${trialDaysLeft} días`}. Contáctanos para activar tu plan y seguir usándolo.
            </span>
            <a
              href="/#contacto"
              className="font-semibold text-brand hover:underline"
            >
              Activar mi plan
            </a>
          </div>
        )}
        {children}
      </main>
      {planHas(profile.plan, "assistant") && !!process.env.ANTHROPIC_API_KEY && <AssistantChat name={profile.fullName} />}
    </div>
  );
}
