-- El negocio se crea al confirmar el email (lib/signup.ts → finishSignup), con
-- la sesión del propio usuario. Antes se creaba nada más registrarse, con la
-- clave pública, y así los bots creaban negocios sin confirmar nunca el email.
--
-- APLICAR DESPUÉS DE DESPLEGAR el código que llama a finishSignup: con el
-- código anterior, que llama a esta función justo tras el registro (sin email
-- confirmado), las altas nuevas fallarían.
create or replace function public.create_signup_company(p_user uuid, p_email text, p_full_name text, p_business text, p_vertical text, p_plan text, p_modules text[], p_sector_other text DEFAULT NULL::text)
 returns uuid language plpgsql security definer set search_path to 'public'
as $function$
declare v_company uuid;
begin
  -- Solo el propio usuario, con sesión y email confirmado, y alta reciente (7 días).
  if auth.uid() is null or auth.uid() <> p_user then raise exception 'No autorizado'; end if;
  if not exists (select 1 from auth.users where id = p_user and lower(email) = lower(p_email)
                 and email_confirmed_at is not null and created_at > now() - interval '7 days') then
    raise exception 'Usuario no válido';
  end if;
  if not public.signup_text_ok(p_full_name, 80) or not public.signup_text_ok(p_business, 100)
     or (p_sector_other is not null and trim(p_sector_other) <> '' and not public.signup_text_ok(p_sector_other, 80))
     or coalesce(array_length(p_modules, 1), 0) > 30 then
    raise exception 'Datos no válidos';
  end if;
  if exists (select 1 from company_users where user_id = p_user) then raise exception 'Ya tiene negocio'; end if;
  insert into companies (name, vertical, sector_other, business_type, plan, email, onboarded, activated, trial_ends_at)
  values (trim(p_business), p_vertical, nullif(trim(coalesce(p_sector_other, '')), ''), 'autonomo', 'smart', lower(p_email), true, true, now() + interval '14 days')
  returning id into v_company;
  insert into company_users (company_id, user_id, role, full_name) values (v_company, p_user, 'owner', trim(p_full_name));
  insert into company_modules (company_id, module_key, enabled) select v_company, unnest(p_modules), true;
  insert into notifications (company_id, source, kind, full_name, email, message, status)
  values ('5a279e59-d107-4341-80a2-f33bb5f71b24', 'registro', 'alta', trim(p_full_name), lower(p_email),
          'Nueva cuenta en prueba gratuita (14 días): ' || trim(p_business) || '. Gestiónala en Cuentas.', 'nueva');
  return v_company;
end $function$;
revoke execute on function public.create_signup_company(uuid, text, text, text, text, text, text[], text) from public, anon;
grant execute on function public.create_signup_company(uuid, text, text, text, text, text, text[], text) to authenticated;
