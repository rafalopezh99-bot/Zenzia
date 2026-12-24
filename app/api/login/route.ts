import { NextResponse } from "next/server";
import { createClient } from "@/lib/supabase/server";
import { finishSignup } from "@/lib/signup";
import { captchaToken } from "@/lib/signupGuard";

// Login como ruta normal: sigue funcionando aunque la página de login se
// abriera con una versión anterior de la app (las server actions cambian de id).
export async function POST(req: Request) {
  const form = await req.formData();
  const supabase = await createClient();
  const { error } = await supabase.auth.signInWithPassword({
    email: String(form.get("email") ?? ""),
    password: String(form.get("password") ?? ""),
    options: { captchaToken: captchaToken(form) },
  });
  if (error) {
    const msg = /captcha/i.test(error.message) ? "Completa la verificación de seguridad y vuelve a intentarlo." : error.message;
    return NextResponse.json({ error: msg });
  }
  // Alta confirmada cuyo negocio aún no se había creado (ver lib/signup.ts).
  if (!(await finishSignup(supabase))) {
    await supabase.auth.signOut();
    return NextResponse.json({ error: "Tu cuenta no tiene ningún negocio asociado. Escríbenos por WhatsApp al 673 895 732." });
  }
  return NextResponse.json({ error: null });
}
