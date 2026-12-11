# -*- coding: utf-8 -*-
"""MOM.6 records. Same tuple layout as records_mom3.py. Example rows are training only."""
R = []


def r(name, s, n, title, codes, shows, cols, example, refs):
    R.append((name, s, n, title, codes, shows, cols, example, refs))


r("MOM.6_Record_01_five_rights_bedside_observation_audit", 6, 1, "Bedside Observation of Giving a Medicine: Record",
  "MOM.6.a",
  ["Each time a person watched a dose being given, and what was checked."],
  ["Date and time", "Ward", "Person observed", "Patient identified (yes or no)", "Order read (yes or no)",
   "Medicine, strength, route and time checked (yes or no)", "Observer"],
  ["15-09-2026, 08:15", "Ward 2", "Nurse AB", "Yes", "Yes", "Yes", "CD"], ["DGHSM6", "WHOS2"])
r("MOM.6_Record_02_prepared_medication_labelling_compliance_log", 6, 2, "Prepared Medicines: Label Check Log",
  "MOM.6.b",
  ["Each spot check that a medicine that was drawn up or mixed was labelled before the next was prepared."],
  ["Date and time", "Ward", "Medicine", "Labelled before next preparation (yes or no)", "Label complete (yes or no)",
   "Action", "Checked by"],
  ["15-09-2026, 09:00", "Ward 2", "Injection X", "Yes", "Yes", "None", "CD"], [])
r("MOM.6_Record_03_patient_identification_compliance_audit", 6, 3, "Patient Identification Before a Dose: Record",
  "MOM.6.c",
  ["Each spot check that the patient was identified with at least two identifiers before a dose."],
  ["Date and time", "Ward", "Patient ID", "Identity band checked (yes or no)", "Patient or family asked to say the "
   "name (yes or no)", "Problem found", "Checked by"],
  ["15-09-2026, 10:20", "Ward 2", "SH-000340", "Yes", "Yes", "None", "CD"], ["DGHSM6", "WHOS2"])
r("MOM.6_Record_04_medication_verification_inspection_incident_log", 6, 4,
  "Medicine Did Not Match the Order: Log", "MOM.6.d",
  ["Each time the medicine did not match the order or looked wrong, and what was done."],
  ["Date and time", "Patient ID", "Medicine and order", "What did not match", "Pharmacist or doctor asked",
   "Outcome", "Reported by"],
  ["15-09-2026, 11:05", "SH-000342", "Tablet X 500 mg", "Label said 250 mg", "Pharmacist AB", "Medicine changed",
   "CD"], ["NCCDEF"])
r("MOM.6_Record_05_strength_route_timing_error_near_miss_log", 6, 5,
  "Strength, Route or Time Did Not Match the Order: Log", "MOM.6.e",
  ["Each time the strength, route or time did not match the order, whether or not a dose was given."],
  ["Date and time", "Patient ID", "Medicine", "What did not match (strength, route, time)",
   "Dose given (yes or no)", "Doctor told at", "Reported by"],
  ["15-09-2026, 12:00", "SH-000345", "Injection X", "Time", "No", "12:05", "CD"], ["NCCDEF"])
r("MOM.6_Record_06_tubing_connection_spot_check_log", 6, 6, "Tubes and Lines: Spot Check Log", "MOM.6.f",
  ["Each spot check that lines were traced and high-risk catheters were labelled."],
  ["Date and time", "Ward", "Patient ID", "Line traced to its source (yes or no)",
   "High-risk catheter labelled (yes or no or not present)", "Problem found", "Checked by"],
  ["15-09-2026, 14:00", "ICU", "SH-000350", "Yes", "Yes", "None", "CD"], ["WHOS7"])
r("MOM.6_Record_07_mar_completeness_timeliness_audit", 6, 7, "Dose Records: Completeness Check", "MOM.6.g",
  ["Each check of a sample of records of doses given, for completeness and timing."],
  ["Date", "Patient ID", "Medicine", "Entry complete (yes or no)", "Written at the time of the dose (yes or no)",
   "What was missing", "Checked by"],
  ["16-09-2026", "SH-000352", "Tablet X 500 mg", "No", "Yes", "Signature missing", "CD"], ["DGHSM6"])
r("MOM.6_Record_08_self_administration_authorisation_competence_record", 6, 8,
  "Patient Taking His or Her Own Medicine: Record", "MOM.6.h",
  ["Each patient allowed to take his or her own medicine: the order, the checks and any stop."],
  ["Date", "Patient ID", "Medicine", "Doctor's order seen (yes or no)", "Pharmacist checked medicine (yes or no)",
   "Patient shown how to take it (yes or no)", "Stopped on", "Reason for stopping"],
  ["16-09-2026", "SH-000355", "Inhaler X", "Yes", "Yes", "Yes", "", ""], [])
r("MOM.6_Record_09_outside_medication_approval_verification_record", 6, 9, "Medicines From Outside: Record", "MOM.6.i",
  ["Each medicine brought from outside, the check by the pharmacist and the doctor's order."],
  ["Date", "Patient ID", "Medicine, strength and expiry date", "Pharmacist checked (yes or no)",
   "Doctor's order seen (yes or no)", "Kept or returned", "Entered by"],
  ["16-09-2026", "SH-000358", "Tablet Y 10 mg, 06-2027", "Yes", "Yes", "Kept in ward", "CD"], [])
r("MOM.6_Record_10_administration_stop_work_withheld_dose_log", 6, 10, "Doses Held Back: Log", "MOM.6.a to MOM.6.i",
  ["Each dose held back because a check was not met, and what was decided."],
  ["Date and time", "Patient ID", "Medicine", "Why the dose was held back", "Doctor told at", "Outcome",
   "Nurse"],
  ["17-09-2026, 08:00", "SH-000360", "Injection X", "Identity band missing", "08:05", "Given at 08:30 after "
   "identity confirmed", "CD"], ["WHOS2"])
