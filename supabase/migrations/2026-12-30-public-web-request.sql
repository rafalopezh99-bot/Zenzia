-- Formulario de contacto/reserva de las webs de clientes -> bandeja de Notificaciones del panel.
create or replace function public.public_web_request(p_company uuid, p_full_name text, p_email text, p_phone text, p_message text)
returns boolean language plpgsql security definer set search_path = public as $$
begin
  if p_company is null or not exists (select 1 from companies where id = p_company) then return false; end if;
  if coalesce(btrim(p_full_name),'') = '' or (coalesce(btrim(p_email),'') = '' and coalesce(btrim(p_phone),'') = '') then return false; end if;
  if (select count(*) from notifications where company_id = p_company and source = 'formulario_web' and created_at > now() - interval '1 hour') >= 30 then return false; end if;
  insert into notifications (company_id, kind, source, full_name, email, phone, message, status)
  values (p_company, 'lead', 'formulario_web', left(btrim(p_full_name),120), nullif(left(btrim(p_email),160),''), nullif(left(btrim(p_phone),40),''), nullif(left(btrim(p_message),1000),''), 'nueva');
  return true;
end $$;
revoke all on function public.public_web_request(uuid,text,text,text,text) from public;
grant execute on function public.public_web_request(uuid,text,text,text,text) to anon, authenticated;
