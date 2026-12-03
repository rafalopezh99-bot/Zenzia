import { createHmac, timingSafeEqual } from "crypto";

// Filtros anti-bot del registro (lib/signup.ts). Los bots creaban cuentas con
// enlaces de spam en el nombre ("ROCKSTAR GAMES PROMO", telegra.ph…) desde
// dominios de email desechables. Capas:
// 1. Campo trampa oculto ("website"): una persona no lo ve ni lo rellena.
// 2. Sello de tiempo firmado ("t"): el formulario tiene que llevar abierto al
//    menos 3 s y como mucho 2 h (los bots lo envían al instante o reutilizan
//    uno viejo).
// 3. Límite de intentos por IP.
// 4. Textos sin enlaces ni reclamos (igual que signup_text_ok en la base de datos).
// 5. Dominios de email desechables bloqueados.
// 6. Captcha (Cloudflare Turnstile) si NEXT_PUBLIC_TURNSTILE_SITE_KEY está
//    configurada: lo verifica Supabase Auth (ver README, "Seguridad del registro").

const MIN_MS = 3_000;
const MAX_MS = 2 * 60 * 60 * 1000;

function secret(): string | null {
  return process.env.SIGNUP_FORM_SECRET || process.env.SUPABASE_SERVICE_ROLE_KEY || process.env.CRON_SECRET || null;
}
const sign = (ts: string, key: string) => createHmac("sha256", key).update(`zz-signup.${ts}`).digest("base64url");

// Valor del campo oculto "t" que se pinta al cargar el formulario.
export function formStamp(): string {
  const ts = String(Date.now());
  const key = secret();
  return key ? `${ts}.${sign(ts, key)}` : ts;
}

export function stampOk(value: string): boolean {
  const [ts, sig] = value.split(".");
  const age = Date.now() - Number(ts);
  if (!Number.isFinite(age) || age < MIN_MS || age > MAX_MS) return false;
  const key = secret();
  if (!key) return true;
  if (!sig) return false;
  const a = Buffer.from(sig);
  const b = Buffer.from(sign(ts, key));
  return a.length === b.length && timingSafeEqual(a, b);
}

// Mismo criterio que public.signup_text_ok (migración 2026-12-03a).
const SPAM_RE = /(https?:|:\/\/|www\.|\.(ph|ru|cn|xyz|top|link|click)\b|t\.me\/|telegra|bit\.ly|promo ?code|bonus|\$\s?\d|<|>)/i;
const SYMBOLS_RE = /[←-⇿➠-➿\u{1F300}-\u{1FAFF}]/u;
export function textOk(t: string, max: number): boolean {
  const s = t.trim();
  return s.length >= 1 && s.length <= max && !SPAM_RE.test(s) && !SYMBOLS_RE.test(s);
}

// Dominios de email desechables o usados por los bots que ya han entrado.
const DISPOSABLE = new Set([
  "fldubai.com", "maxxspace.com", "mailinator.com", "guerrillamail.com", "guerrillamail.info", "sharklasers.com",
  "10minutemail.com", "10minutemail.net", "tempmail.com", "temp-mail.org", "temp-mail.io", "tempmail.net", "yopmail.com",
  "yopmail.net", "trashmail.com", "getnada.com", "nada.email", "dispostable.com", "maildrop.cc", "mintemail.com",
  "throwawaymail.com", "fakeinbox.com", "mohmal.com", "emailondeck.com", "mailnesia.com", "tempr.email", "discard.email",
  "spamgourmet.com", "mailcatch.com", "moakt.com", "tmail.ws", "tmpmail.org", "tmpmail.net", "burnermail.io", "inboxkitten.com",
  "1secmail.com", "1secmail.org", "1secmail.net", "emltmp.com", "spymail.one", "dropmail.me", "mail.tm", "mailpoof.com",
]);
export function emailOk(email: string): boolean {
  if (email.length > 254 || !/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(email)) return false;
  return !DISPOSABLE.has(email.split("@")[1].toLowerCase());
}

// Límite de intentos por IP (por instancia del servidor; el límite fuerte lo
// ponen Supabase Auth y el captcha).
const hits = new Map<string, { n: number; at: number }>();
export function tooManyAttempts(ip: string, max = 5, windowMs = 60 * 60 * 1000): boolean {
  const now = Date.now();
  if (hits.size > 5000) for (const [k, v] of hits) if (now - v.at > windowMs) hits.delete(k);
  const h = hits.get(ip);
  if (!h || now - h.at > windowMs) {
    hits.set(ip, { n: 1, at: now });
    return false;
  }
  return ++h.n > max;
}

export function clientIp(req: Request): string {
  return (
    req.headers.get("x-nf-client-connection-ip") ||
    req.headers.get("x-forwarded-for")?.split(",")[0].trim() ||
    req.headers.get("x-real-ip") ||
    "unknown"
  );
}

// Token del captcha que añade el widget de Turnstile al formulario.
export const captchaEnabled = () => !!process.env.NEXT_PUBLIC_TURNSTILE_SITE_KEY;
export function captchaToken(form: FormData): string | undefined {
  const t = String(form.get("cf-turnstile-response") ?? "").trim();
  return t || undefined;
}
