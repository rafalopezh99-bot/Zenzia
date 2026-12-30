# Zenzia · notas para Claude

## Webs de clientes con formulario (regla fija de Rafa)
Toda web de cliente que tenga formulario de contacto/reserva Y cuyo cliente tenga panel en Zenzia se conecta a Zenzia
(si el cliente no tiene panel, p. ej. Limpieza Vega, el formulario se deja como esté, p. ej. abriendo WhatsApp):
- La web hace `POST https://app.zenzia.es/api/web-form/<company_id>` con JSON
  `{nombre, email, telefono, interes, mensaje, website}` (`website` = honeypot vacío).
- Esa ruta (`app/api/web-form/[companyId]/route.ts`) guarda la solicitud en Notificaciones del panel
  (RPC `public_web_request`), manda correo al negocio (`companies.email`) y confirmación al cliente.
- Respaldo si la ruta falla: llamar directo a la RPC `public_web_request` de Supabase con la clave pública.
- Ejemplo de referencia: `web-sites/garo-oposiciones/js/site.js`.
- Comprobar que la empresa tiene `companies.email`; si no, pedírselo a Rafa.
- No hace falta Netlify Pro ni notificaciones de Netlify Forms.
- Las plazas de cursos solo se descuentan cuando el negocio da de alta al alumno en el panel.
