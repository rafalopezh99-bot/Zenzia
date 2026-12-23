// Planes Zenzia (Start / Smart / Pro): única fuente de verdad de qué
// desbloquea cada plan. El plan se guarda en companies.plan.
//
// El plan marca el MÁXIMO permitido y el vertical decide qué tiene sentido
// para ese negocio: un módulo se ve solo si cumple las dos cosas.
import { createClient } from "@/lib/supabase/server";
import type { ModuleDef, ModuleKey } from "@/lib/modules";
import type { WidgetKey } from "@/lib/widgets";

// "web" es un plan interno (no se vende en la web): solo "Mi web" y su galería.
// Si la empresa tiene además el módulo "web_gestion" (company_modules), se le
// abren contactos/alumnos, cobros y facturación (ver app/(dashboard)/layout.tsx).
export type PlanKey = "start" | "smart" | "pro" | "web";

export const PLAN_LABEL: Record<PlanKey, string> = { start: "Start", smart: "Smart", pro: "Pro", web: "Web" };

// Límites (null = ilimitado, 0 = no incluido). En Start, los clientes se
// cuentan en total, no por mes.
export type LimitKey = "contacts" | "invoices" | "quotes" | "proformas";

export const PLAN_LIMITS: Record<PlanKey, Record<LimitKey, number | null>> = {
  start: { contacts: 40, invoices: null, quotes: null, proformas: null },
  smart: { contacts: null, invoices: null, quotes: null, proformas: null },
  pro: { contacts: null, invoices: null, quotes: null, proformas: null },
  web: { contacts: null, invoices: null, quotes: 0, proformas: 0 },
};

export const PLAN_USERS: Record<PlanKey, number | null> = { start: 1, smart: 3, pro: 10, web: 1 };

// Start: panel, clientes, agenda, facturación y presupuestos. Smart y Pro
// tienen todos los módulos que active su vertical (Mi Web, solo Pro).
const START_MODULES: ModuleKey[] = ["agenda", "facturacion", "presupuestos"];

export function planAllowsModule(plan: PlanKey, key: ModuleKey): boolean {
  if (plan === "web") return key === "sitio_web";
  if (key === "sitio_web") return plan === "pro";
  return plan !== "start" || START_MODULES.includes(key);
}

export function filterModulesByPlan(modules: ModuleDef[], plan: PlanKey) {
  return modules.filter((m) => planAllowsModule(plan, m.key));
}

// Funciones sueltas que no son módulos.

export function planAllowsNotifications(plan: PlanKey) {
  return plan !== "start";
}

// Funciones de Smart y Pro (ver lib/planContent.ts para el texto comercial).
export type PlanFeature = "booking" | "email_reminders" | "whatsapp" | "reviews" | "winback" | "portal" | "assistant";
const FEATURE_MIN_PLAN: Record<PlanFeature, PlanKey> = {
  booking: "smart",
  email_reminders: "smart",
  whatsapp: "pro",
  reviews: "smart",
  winback: "smart",
  portal: "pro",
  assistant: "pro",
};
const PLAN_RANK: Record<PlanKey, number> = { start: 0, smart: 1, pro: 2, web: -1 };

export function planHas(plan: PlanKey, feature: PlanFeature) {
  return PLAN_RANK[plan] >= PLAN_RANK[FEATURE_MIN_PLAN[feature]];
}

// Start: dashboard completo salvo lo de funciones que no incluye.
const START_HIDDEN_WIDGETS: WidgetKey[] = ["stat_proveedores", "stat_notificaciones", "leads_pipeline"];

export function planAllowsWidget(plan: PlanKey, key: WidgetKey) {
  return plan !== "start" || !START_HIDDEN_WIDGETS.includes(key);
}

export function toPlanKey(raw: unknown): PlanKey {
  return raw === "smart" || raw === "pro" || raw === "web" ? raw : "start";
}

const LIMIT_TABLE: Record<LimitKey, string> = {
  contacts: "contacts",
  invoices: "invoices",
  quotes: "quotes",
  proformas: "quotes",
};
// Presupuestos y proformas comparten tabla (quotes), se distinguen por kind.
const LIMIT_KIND: Partial<Record<LimitKey, string>> = { quotes: "presupuesto", proformas: "proforma" };
const LIMIT_NOUN: Record<LimitKey, string> = {
  contacts: "clientes",
  invoices: "facturas",
  quotes: "presupuestos",
  proformas: "proformas",
};

// Lanza un error legible si la empresa ya ha llegado al límite mensual de su
// plan. RLS ya limita el conteo a la empresa del usuario.
export async function assertWithinLimit(plan: PlanKey, key: LimitKey) {
  const limit = PLAN_LIMITS[plan][key];
  if (limit === null) return;
  if (limit === 0) {
    throw new Error(`Las ${LIMIT_NOUN[key]} no están incluidas en el plan ${PLAN_LABEL[plan]}. Mejora tu plan para usarlas.`);
  }
  if (plan === "start" && key === "contacts") {
    const { count } = await (await createClient()).from("contacts").select("id", { count: "exact", head: true });
    if ((count ?? 0) >= limit) {
      throw new Error(`Has llegado al límite de ${limit} clientes del plan ${PLAN_LABEL[plan]}. Mejora tu plan para seguir.`);
    }
    return;
  }

  const now = new Date();
  const monthStart = new Date(now.getFullYear(), now.getMonth(), 1).toISOString();
  const supabase = await createClient();
  let query = supabase.from(LIMIT_TABLE[key]).select("id", { count: "exact", head: true }).gte("created_at", monthStart);
  const kind = LIMIT_KIND[key];
  if (kind) query = query.eq("kind", kind);
  if (key === "contacts") query = query.is("custom_fields->>imported", null);
  const { count } = await query;

  if ((count ?? 0) >= limit) {
    throw new Error(
      `Has llegado al límite de ${limit} ${LIMIT_NOUN[key]} al mes del plan ${PLAN_LABEL[plan]}. Mejora tu plan para seguir.`
    );
  }
}
