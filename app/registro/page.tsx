import Link from "next/link";
import { Card, Input, Select, PrimaryButton } from "@/components/ui";
import { VERTICAL_CATALOG, VERTICAL_CATEGORIES } from "@/lib/verticals";
import ZenziaLogo from "@/components/ZenziaLogo";
import Captcha from "@/components/Captcha";
import { formStamp } from "@/lib/signupGuard";

// Alta de cuenta en Zenzia (autoservicio): crea usuario, negocio y módulos
// de su sector. Después: asistente inicial (/onboarding) y pago del plan
// elegido en /planes (con días de prueba si Stripe está configurado).
export default async function RegistroPage(props: { searchParams: Promise<{ plan?: string; error?: string }> }) {
  const searchParams = await props.searchParams;

  return (
    <div className="flex min-h-screen flex-col items-center justify-center gap-4 bg-paper px-4 py-10">
      <Card className="w-full max-w-lg">
        <div className="mb-1 flex items-center justify-center">
          <ZenziaLogo className="h-14 w-auto" />
        </div>
        <p className="mb-6 text-center text-sm text-slate">Crea tu cuenta y pruébalo gratis 14 días, sin tarjeta.</p>

        {searchParams.error && (
          <p className="mb-4 rounded-xl bg-red-50 px-4 py-3 text-sm text-red-700">{searchParams.error}</p>
        )}

        <form action="/api/registro" method="post" className="space-y-3">
          {/* Anti-bots (lib/signupGuard.ts): sello de tiempo firmado y campo trampa que una persona no ve. */}
          <input type="hidden" name="t" value={formStamp()} />
          <div aria-hidden="true" className="absolute -left-[9999px] h-0 w-0 overflow-hidden">
            <label>
              No rellenes este campo
              <input type="text" name="website" tabIndex={-1} autoComplete="off" />
            </label>
          </div>
          <Input name="full_name" placeholder="Tu nombre" required maxLength={80} className="w-full" />
          <Input name="business_name" placeholder="Nombre de tu consulta o negocio" required maxLength={100} className="w-full" />
          <div className="group space-y-3">
          <Select name="vertical" required defaultValue="" className="w-full">
            <option value="" disabled>
              ¿A qué te dedicas?
            </option>
            {VERTICAL_CATEGORIES.map((category) => (
              <optgroup key={category} label={category}>
                {VERTICAL_CATALOG.filter((v) => v.category === category).map((v) => (
                  <option key={v.key} value={v.key}>
                    {v.label}
                  </option>
                ))}
              </optgroup>
            ))}
          </Select>
          <Input name="sector_other" placeholder="Escribe a qué te dedicas" className="hidden group-has-[option[value=otros]:checked]:block w-full" />
          </div>
          <p className="rounded-xl bg-paper-deep px-3 py-2 text-xs text-slate">
            Prueba gratis durante 14 días, sin tarjeta. Para contratar un plan después, escríbenos por el formulario de contacto.
          </p>
          <Input name="email" type="email" placeholder="Email" required className="w-full" />
          <Input name="password" type="password" placeholder="Contraseña (mínimo 8 caracteres)" minLength={8} required className="w-full" />
          <label className="flex items-start gap-2 text-xs text-slate">
            <input type="checkbox" name="terms" required className="mt-0.5" />
            <span>
              Acepto las{" "}
              <Link href="/condiciones" className="text-brand hover:underline">
                condiciones de contratación
              </Link>
              , el{" "}
              <Link href="/encargado" className="text-brand hover:underline">
                contrato de encargado del tratamiento
              </Link>{" "}
              y la{" "}
              <Link href="/privacidad" className="text-brand hover:underline">
                política de privacidad
              </Link>
              .
            </span>
          </label>
          <Captcha />
          <PrimaryButton className="w-full">Crear cuenta</PrimaryButton>
        </form>

        <p className="mt-4 text-center text-xs text-slate">
          ¿Ya tienes cuenta?{" "}
          <Link href="/login" className="text-brand hover:underline">
            Inicia sesión
          </Link>
        </p>
      </Card>
      <Link href="/" className="text-xs text-slate transition hover:text-ink">
        ‹ Volver a zenzia.es
      </Link>
    </div>
  );
}
