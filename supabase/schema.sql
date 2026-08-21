-- Run this in the Supabase SQL editor (Project > SQL Editor > New query).

create table if not exists jobs (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  company text not null,
  role text not null,
  date_applied date not null,
  status text not null default 'applied',
  source text,
  notes text,
  created_at timestamptz not null default now()
);

create index if not exists jobs_user_id_date_applied_idx on jobs (user_id, date_applied);

alter table jobs enable row level security;

create policy "Users can select their own jobs"
  on jobs for select
  using (auth.uid() = user_id);

create policy "Users can insert their own jobs"
  on jobs for insert
  with check (auth.uid() = user_id);

create policy "Users can update their own jobs"
  on jobs for update
  using (auth.uid() = user_id)
  with check (auth.uid() = user_id);

create policy "Users can delete their own jobs"
  on jobs for delete
  using (auth.uid() = user_id);
