-- Optional start and end times for private calendar entries.
-- Empty start time means an all-day entry (the previous behaviour).

alter table public.calendar_items
  add column start_time time,
  add column end_time   time,
  add constraint calendar_items_times check (end_time is null or (start_time is not null and end_time >= start_time));
