-- Parche inmediato contra el spam de registro (aplicado el 03/12/2026):
-- bots que crean cuentas con enlaces en el nombre ("ROCKSTAR GAMES PROMO",
-- telegra.ph...) para que lleguen en los avisos de alta. Compatible con el
-- código desplegado: solo añade validación a los textos.
create or replace function public.signup_text_ok(t text, max_len int default 100)
returns boolean language sql immutable set search_path = public as $$
  select t is not null
     and length(trim(t)) between 1 and max_len
     and t !~* '(https?:|://|www\.|\.(ph|ru|cn|xyz|top|link|click)\y|t\.me/|telegra|bit\.ly|promo ?code|bonus|\$\s?\d|<|>)'
     and t !~ '[←-⇿➠-➿\U0001F300-\U0001FAFF]';
$$;

create or replace function public.create_signup_company(p_user uuid, p_email text, p_full_name text, p_business text, p_vertical text, p_plan text, p_modules text[], p_sector_other text DEFAULT NULL::text)
 returns uuid language plpgsql security definer set search_path to 'public'
as $function$
declare v_company uuid;
begin
  if not exists (select 1 from auth.users where id = p_user and lower(email) = lower(p_email) and created_at > now() - interval '30 minutes') then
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
