import { createServerClient } from "@supabase/ssr";
import { NextResponse, type NextRequest } from "next/server";

export async function updateSession(request: NextRequest) {
  let supabaseResponse = NextResponse.next({ request });

  const supabase = createServerClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!,
    {
      cookies: {
        getAll() {
          return request.cookies.getAll();
        },
        setAll(cookiesToSet) {
          cookiesToSet.forEach(({ name, value }) => request.cookies.set(name, value));
          supabaseResponse = NextResponse.next({ request });
          cookiesToSet.forEach(({ name, value, options }) =>
            supabaseResponse.cookies.set(name, value, options)
          );
        },
      },
    }
  );

  // getClaims() comprueba la firma del token en local con la clave pública
  // del proyecto (ES256, se descarga una vez y queda en caché) y lo renueva
  // si ha caducado. getUser() hacía un viaje a Supabase en cada página;
  // como el servidor está lejos de la base de datos, ese viaje se notaba.
  // Diferencia: una sesión cerrada en otro dispositivo sigue valiendo aquí
  // hasta que caduca su token (1 hora como mucho).
  await supabase.auth.getClaims();

  return supabaseResponse;
}
