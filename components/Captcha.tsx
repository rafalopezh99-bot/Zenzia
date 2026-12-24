"use client";

import Script from "next/script";
import { useEffect, useRef } from "react";

declare global {
  interface Window {
    turnstile?: { render: (el: HTMLElement, opts: Record<string, unknown>) => string; reset: (id?: string) => void; remove: (id: string) => void };
  }
}

// Verificación anti-bots de Cloudflare Turnstile (registro, login y recuperar
// contraseña). Solo aparece si NEXT_PUBLIC_TURNSTILE_SITE_KEY está configurada.
// El widget añade al formulario el campo "cf-turnstile-response", que el
// servidor pasa a Supabase Auth como captchaToken (Supabase lo verifica).
// `resetKey`: cámbialo para pedir un token nuevo (los tokens son de un solo uso).
export default function Captcha({ resetKey = 0 }: { resetKey?: number }) {
  const siteKey = process.env.NEXT_PUBLIC_TURNSTILE_SITE_KEY;
  const el = useRef<HTMLDivElement>(null);
  const id = useRef<string | null>(null);

  useEffect(() => {
    if (!siteKey) return;
    let cancelled = false;
    const mount = () => {
      if (cancelled || !el.current || !window.turnstile) return false;
      if (id.current) window.turnstile.remove(id.current);
      id.current = window.turnstile.render(el.current, { sitekey: siteKey, language: "es", theme: "auto" });
      return true;
    };
    if (!mount()) {
      const timer = setInterval(() => mount() && clearInterval(timer), 200);
      return () => {
        cancelled = true;
        clearInterval(timer);
      };
    }
    return () => {
      cancelled = true;
    };
  }, [siteKey, resetKey]);

  if (!siteKey) return null;
  return (
    <>
      <Script src="https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit" strategy="afterInteractive" />
      <div ref={el} className="flex min-h-[65px] justify-center" />
    </>
  );
}
