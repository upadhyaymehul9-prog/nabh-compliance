-- Countdown + Monday email (Dec 2026). Run one statement at a time.

-- 1. Target NABH assessment date, one per hospital per programme.
CREATE TABLE public.nabh_targets (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  hospital_id uuid NOT NULL REFERENCES public.hospitals(id) ON DELETE CASCADE,
  programme text NOT NULL CHECK (programme IN ('hco_full','shco_full','eco_full','hco_elc','shco_elc','dental_elc')),
  target_date date NOT NULL,
  updated_by uuid REFERENCES auth.users(id) ON DELETE SET NULL,
  updated_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (hospital_id, programme)
);

-- 2.
ALTER TABLE public.nabh_targets ENABLE ROW LEVEL SECURITY;

-- 3. Same rule as the other hospital tables: members of the hospital only.
CREATE POLICY nabh_targets_member_all ON public.nabh_targets FOR ALL TO authenticated
  USING (hospital_id IN (SELECT profiles.hospital_id FROM profiles WHERE profiles.id = auth.uid()))
  WITH CHECK (hospital_id IN (SELECT profiles.hospital_id FROM profiles WHERE profiles.id = auth.uid()));

-- 4. Users who clicked "unsubscribe" in the Monday email. Only the edge function reads it.
CREATE TABLE public.email_optouts (
  user_id uuid PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,
  created_at timestamptz NOT NULL DEFAULT now()
);

-- 5.
ALTER TABLE public.email_optouts ENABLE ROW LEVEL SECURITY;

-- 6. One row per Monday email sent, so nobody gets two in one week.
CREATE TABLE public.weekly_email_log (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id uuid NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
  hospital_id uuid NOT NULL REFERENCES public.hospitals(id) ON DELETE CASCADE,
  programme text,
  week_start date NOT NULL,
  sent_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (user_id, week_start)
);

-- 7.
ALTER TABLE public.weekly_email_log ENABLE ROW LEVEL SECURITY;
