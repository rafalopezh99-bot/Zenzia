-- Módulo "Cursos": cursos con plazas y alumnos apuntados.
--
-- El dueño crea cursos con su número de plazas y apunta a sus alumnos
-- (contacts). Las plazas libres = plazas - alumnos apuntados. Si el curso
-- tiene "show_on_web", la web pública (estática) las lee de
-- app/api/cursos/<company_id> → public_courses(), que solo devuelve nombre,
-- plazas y plazas libres (nunca quién está apuntado).

insert into modules (key, name, description) values
  ('cursos', 'Cursos', 'Cursos con plazas; las plazas libres se muestran en la web')
on conflict (key) do nothing;

create table public.courses (
  id uuid primary key default gen_random_uuid(),
  company_id uuid not null references public.companies(id) on delete cascade,
  name text not null,
  description text,
  seats int not null default 0 check (seats >= 0),
  show_on_web boolean not null default true,
  active boolean not null default true,
  position int not null default 0,
  created_at timestamptz not null default now()
);
create index courses_company_idx on public.courses(company_id, active, position);

create table public.course_students (
  course_id uuid not null references public.courses(id) on delete cascade,
  contact_id uuid not null references public.contacts(id) on delete cascade,
  company_id uuid not null references public.companies(id) on delete cascade,
  created_at timestamptz not null default now(),
  primary key (course_id, contact_id)
);
create index course_students_contact_idx on public.course_students(contact_id);

alter table public.courses enable row level security;
alter table public.course_students enable row level security;
create policy "member full access courses" on public.courses for all
  using (company_id in (select auth_company_ids())) with check (company_id in (select auth_company_ids()));
create policy "member full access course_students" on public.course_students for all
  using (company_id in (select auth_company_ids())) with check (company_id in (select auth_company_ids()));

create or replace function public.public_courses(p_company uuid)
returns jsonb language sql stable security definer set search_path = public as $$
  select case when not exists (
      select 1 from company_modules m where m.company_id = p_company and m.module_key = 'cursos' and m.enabled
    ) then null else coalesce((
      select jsonb_agg(jsonb_build_object(
               'id', c.id, 'name', c.name, 'description', c.description, 'seats', c.seats,
               'free', greatest(c.seats - (select count(*) from course_students s where s.course_id = c.id), 0))
             order by c.position, c.created_at)
      from courses c where c.company_id = p_company and c.active and c.show_on_web
    ), '[]'::jsonb) end
$$;
grant execute on function public.public_courses(uuid) to anon, authenticated;

-- v2: tipo de curso, fechas, matrícula abierta y estado del alumno en el curso.
-- Solo cuentan las plazas de los alumnos "activo"; la web solo muestra cursos
-- con la matrícula abierta que no han terminado.
alter table public.courses
  add column kind text not null default 'intensivo',
  add column start_date date,
  add column end_date date,
  add column enrollment_open boolean not null default true;
alter table public.course_students
  add column status text not null default 'activo' check (status in ('activo','baja')),
  add column joined_on date not null default current_date;
create or replace function public.public_courses(p_company uuid)
returns jsonb language sql stable security definer set search_path = public as $$
  select case when not exists (
      select 1 from company_modules m where m.company_id = p_company and m.module_key = 'cursos' and m.enabled
    ) then null else coalesce((
      select jsonb_agg(jsonb_build_object(
               'id', c.id, 'name', c.name, 'description', c.description, 'kind', c.kind,
               'start_date', c.start_date, 'end_date', c.end_date, 'seats', c.seats,
               'free', greatest(c.seats - (select count(*) from course_students s where s.course_id = c.id and s.status = 'activo'), 0))
             order by c.start_date nulls last, c.position, c.created_at)
      from courses c
      where c.company_id = p_company and c.active and c.show_on_web and c.enrollment_open
        and (c.end_date is null or c.end_date >= current_date)
    ), '[]'::jsonb) end
$$;
