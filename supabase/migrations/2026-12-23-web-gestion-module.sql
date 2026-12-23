-- Plan Web + gestión: módulo interno que, en empresas con plan "web", abre
-- contactos/alumnos, cobros y facturación (ver app/(dashboard)/layout.tsx).
insert into public.modules (key, name, description)
values ('web_gestion', 'Web · Gestión', 'Plan Web con alumnos/contactos, cobros y facturación sencilla')
on conflict (key) do nothing;
