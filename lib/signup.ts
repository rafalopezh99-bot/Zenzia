import type { SupabaseClient } from "@supabase/supabase-js";
import { sendEmail, escapeHtml } from "@/lib/messaging";
import { createClient } from "@/lib/supabase/server";
import { VERTICAL_PACKS } from "@/lib/modules";
import { captchaEnabled, captchaToken, emailOk, stampOk, textOk, tooManyAttempts } from "@/lib/signupGuard";

class SignupError extends Error {}
const fail = (msg: string): never => {
  throw new SignupError(msg);
};
// Bots detectados (campo trampa, demasiado rápido…): se les responde como si
// todo hubiera ido bien, para no darles pistas, pero no se crea nada.
class SilentDrop extends Error {}

type SignupData = { full_name: string; business_name: string; vertical: string; sector_other: string | null };

// Alta en autoservicio, en dos pasos:
// 1. /api/registro → doSignup: filtros anti-bot (lib/signupGuard.ts) y alta
//    del usuario en Supabase Auth (con captcha si está configurado). Los datos
//    del negocio se guardan en los metadatos del usuario. NO se crea nada más.
// 2. Al confirmar el email (/auth/callback, o al iniciar sesión si se saltó
//    ese paso) → finishSignup: se crea el negocio, la membresía, los módulos y
//    el aviso al admin (función create_signup_company, que exige sesión y
//    email confirmado). Así, una cuenta que nunca confirma su email (bots) no
//    llega a crear negocio ni a mandar avisos.
async function doSignup(formData: FormData, origin: string, ip: string): Promise<string> {
  // Campo trampa y tiempo de relleno.
  if (String(formData.get("website") ?? "").trim()) throw new SilentDrop();
  if (!stampOk(String(formData.get("t") ?? ""))) throw new SilentDrop();
  if (tooManyAttempts(ip)) fail("Demasiados intentos. Inténtalo dentro de un rato.");

  const full_name = String(formData.get("full_name") ?? "").trim();
  const business_name = String(formData.get("business_name") ?? "").trim();
  const vertical = String(formData.get("vertical") ?? "");
  const sector_other = String(formData.get("sector_other") ?? "").trim() || null;
  const email = String(formData.get("email") ?? "").trim().toLowerCase();
  const password = String(formData.get("password") ?? "");

  if (!full_name || !business_name || !email) fail("Rellena todos los campos");
  if (!textOk(full_name, 80) || !textOk(business_name, 100) || (sector_other && !textOk(sector_other, 80))) {
    fail("El nombre o el negocio no pueden llevar enlaces ni símbolos raros.");
  }
  if (!VERTICAL_PACKS[vertical]) fail("Elige a qué te dedicas");
  if (!emailOk(email)) fail("Usa un email válido (no se admiten emails temporales).");
  if (password.length < 8) fail("La contraseña debe tener al menos 8 caracteres");
  const captcha = captchaToken(formData);
  if (captchaEnabled() && !captcha) fail("Completa la verificación de seguridad.");

  const signup: SignupData = { full_name, business_name, vertical, sector_other };
  const supabase = await createClient();
  const { data, error } = await supabase.auth.signUp({
    email,
    password,
    options: { emailRedirectTo: `${origin}/auth/callback?next=/dashboard`, data: { signup }, captchaToken: captcha },
  });
  if (error && /captcha/i.test(error.message)) fail("No se ha podido verificar que no eres un robot. Vuelve a intentarlo.");
  if (error && /sending/i.test(error.message)) {
    fail("No hemos podido enviarte el email de confirmación. Inténtalo en unos minutos o contacta con soporte (WhatsApp 673 895 732).");
  }
  if (error || !data.user) fail(error?.message ?? "No se pudo crear la cuenta");
  // Email ya registrado: Supabase devuelve un usuario sin identidades.
  if (data.user!.identities?.length === 0) fail("Ese email ya tiene cuenta. Inicia sesión.");

  // Sin confirmación de email (desactivada en Supabase) ya hay sesión: se crea el negocio ya.
  if (data.session) {
    if (!(await finishSignup(supabase))) fail("No se pudo crear tu negocio. Escríbenos por WhatsApp al 673 895 732.");
    return "/onboarding";
  }
  return "/registro/enviado";
}

export async function signupRedirect(formData: FormData, origin: string, ip = "unknown"): Promise<string> {
  try {
    return await doSignup(formData, origin, ip);
  } catch (e) {
    if (e instanceof SilentDrop) return "/registro/enviado";
    const msg = e instanceof SignupError ? e.message : "No se pudo crear la cuenta. Inténtalo de nuevo.";
    return `/registro?error=${encodeURIComponent(msg)}`;
  }
}

// Paso 2: crea el negocio del usuario con sesión si aún no tiene y tiene el
// email confirmado. Devuelve true si el usuario ya tiene (o acaba de tener) negocio.
export async function finishSignup(supabase: SupabaseClient): Promise<boolean> {
  const {
    data: { user },
  } = await supabase.auth.getUser();
  if (!user) return false;
  const { data: member } = await supabase.from("company_users").select("company_id").eq("user_id", user.id).limit(1).maybeSingle();
  if (member) return true;

  const s = (user.user_metadata?.signup ?? null) as SignupData | null;
  if (!s || !user.email || !(user.email_confirmed_at || user.confirmed_at)) return false;
  if (!VERTICAL_PACKS[s.vertical]) return false;

  const { error } = await supabase.rpc("create_signup_company", {
    p_user: user.id,
    p_email: user.email,
    p_full_name: s.full_name,
    p_business: s.business_name,
    p_vertical: s.vertical,
    p_plan: "smart",
    p_modules: VERTICAL_PACKS[s.vertical] ?? [],
    p_sector_other: s.sector_other,
  });
  if (error) return false;

  await sendEmail(
    process.env.ADMIN_EMAIL ?? "zenzia.co@gmail.com",
    `Nueva cuenta en Zenzia: ${s.business_name}`,
    `<p><b>${escapeHtml(s.full_name)}</b> (${escapeHtml(user.email)}) ha creado la cuenta <b>${escapeHtml(s.business_name)}</b> con el plan <b>Smart</b> (prueba gratuita de 14 días). Ha confirmado su email.</p><p>Gestiónala desde Zenzia → Cuentas.</p>`
  ).catch(() => false);
  return true;
}
