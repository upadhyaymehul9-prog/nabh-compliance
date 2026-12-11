# -*- coding: utf-8 -*-
"""MOM.7 records. Same tuple layout as records_mom3.py. Example rows are training only."""
R = []


def r(name, s, n, title, codes, shows, cols, example, refs):
    R.append((name, s, n, title, codes, shows, cols, example, refs))


r("MOM.7_Record_01_post_administration_monitoring_record", 7, 1, "Watching After a Medicine: Record", "MOM.7.a",
  ["What was watched after a medicine was given, and what was seen."],
  ["Date and time", "Patient ID", "Medicine", "What to watch and for how long (as the doctor wrote)",
   "What was seen", "Doctor told (yes or no)", "Nurse"],
  ["18-09-2026, 09:00", "SH-000370", "Injection X", "Rash, breathing, for 30 minutes", "No reaction", "No", "AB"],
  ["DGHSM7"])
r("MOM.7_Record_02_medication_change_based_on_monitoring_record", 7, 2, "Medicine Changed After Watching: Record",
  "MOM.7.b",
  ["Each time a medicine was continued, changed or stopped because of what was seen."],
  ["Date and time", "Patient ID", "Medicine", "What was seen", "Decision (continue, change, stop)", "Reason",
   "Doctor"],
  ["18-09-2026, 11:30", "SH-000372", "Tablet Y 10 mg", "Dizziness", "Change", "Dose too high for the patient",
   "XY"], ["DGHSM7"])
r("MOM.7_Record_03_medication_incident_form_log", 7, 3, "Near Misses, Medication Errors and Bad Drug Reactions: Log",
  "MOM.7.c",
  ["Each near miss, medication error or bad drug reaction, written by the person who found it."],
  ["Date and time", "Patient ID", "Medicine", "Type (near miss, error, bad drug reaction)", "What happened",
   "What was done", "Reported by"],
  ["19-09-2026, 14:15", "SH-000375", "Injection X", "Near miss", "Wrong strength picked, found at check",
   "Right strength given", "AB"], ["NCCDEF", "INC", "PVPI", "DGHSM7"])
r("MOM.7_Record_04_medication_event_reporting_analysis_timeline_record", 7, 4,
  "Reporting and Analysis Times: Record", "MOM.7.d",
  ["For each event, when it happened, when it was reported, when it was analysed and the finding."],
  ["Event number", "Date and time of event", "Date and time reported", "Date analysed",
   "Within the hospital's set times (yes or no)", "Finding", "Analysed by"],
  ["E-001", "19-09-2026, 14:15", "19-09-2026, 14:30", "21-09-2026", "Yes", "Look-alike packs on one shelf", "CD"],
  ["INC", "DGHSM7"])
r("MOM.7_Record_05_medication_event_capa_trend_log", 7, 5, "Action and Patterns: Log", "MOM.7.e",
  ["Each action decided from an analysis, its status, and the patterns the medicine committee found."],
  ["Event number", "Action decided", "Responsible person", "Due date", "Status", "Date closed",
   "Pattern seen by the medicine committee"],
  ["E-001", "Move one of the look-alike packs", "AB", "30-09-2026", "Closed", "28-09-2026",
   "Second look-alike event this quarter"], ["INC", "DGHSM7"])
