-- La cuenta de administración pasa a ser la de Zenzia (zenzia.co@gmail.com)
-- en lugar de la de demostración (demo@zenzia.es), que se va a borrar.
-- Las funciones y la política que llevaban el id de la demo escrito a mano
-- se rehacen con el id nuevo; los avisos reales y las visitas de zenzia.es
-- se mueven a la cuenta de Zenzia para no perderlos con el borrado.
do $$
declare
  old_id constant text := '5a279e59-d107-4341-80a2-f33bb5f71b24';
  new_id constant text := 'fc72a15f-58ba-4159-b8a1-706fe5f54de4';
  f record;
begin
  for f in
    select p.oid from pg_proc p join pg_namespace n on n.oid = p.pronamespace
    where n.nspname = 'public' and p.prosrc like '%' || old_id || '%'
  loop
    execute replace(pg_get_functiondef(f.oid), old_id, new_id);
  end loop;

  drop policy if exists "public landing notification form" on public.notifications;
  execute format(
    'create policy "public landing notification form" on public.notifications for insert to anon with check (company_id = %L::uuid)',
    new_id
  );

  update public.notifications set company_id = new_id::uuid
  where company_id = old_id::uuid and source <> 'reserva_online';
  update public.web_events set company_id = new_id::uuid where company_id = old_id::uuid;
end $$;
