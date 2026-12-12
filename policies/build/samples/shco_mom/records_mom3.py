# -*- coding: utf-8 -*-
"""MOM.3 records. Same tuple layout as records_mom.py. Example rows are training only."""
R = []


def r(name, s, n, title, codes, shows, cols, example, refs):
    R.append((name, s, n, title, codes, shows, cols, example, refs))


r("MOM.3_Record_01_rational_prescribing_guideline_adoption_review", 3, 1, "Prescribing Guidance and Review Record",
  "MOM.3.a",
  ["The guidance the hospital follows for sensible prescribing, and each time the medicine committee looks at how doctors "
   "prescribe."],
  ["Date", "Guidance followed", "What the medicine committee looked at", "Finding", "Action decided", "Medicine committee chair"],
  ["02-09-2026", "National List of Essential Medicines 2022", "Use of generic names in a sample of prescriptions",
   "Mostly generic names", "Remind doctors", "AB"], ["NLEM", "NMC2002"])
r("MOM.3_Record_02_returned_prescription_log", 3, 2, "Incomplete Prescriptions Sent Back: Log", "MOM.3.b",
  ["Each prescription sent back to the doctor because something was missing, and how it was put right."],
  ["Date and time", "Patient ID", "Prescriber", "What was missing", "Sent back to doctor at", "Completed at",
   "Pharmacist"],
  ["04-09-2026, 11:15", "SH-000310", "Dr XY", "Route not written", "11:20", "11:35", "AB"],
  ["DRPRESC", "NMC2002", "PCIREG3"])
r("MOM.3_Record_03_allergy_ascertainment_documentation_record", 3, 3, "Drug Allergy Question: Record", "MOM.3.c",
  ["Each time the patient was asked about drug allergies and earlier bad reactions, and the answer."],
  ["Date and time", "Patient ID", "Asked by", "Allergy or bad reaction (write \"none known\" if none)",
   "Medicine and what happened", "Written in the record (Yes / No)", "Alert put on patient (Yes / No / Not used)"],
  ["05-09-2026, 09:40", "SH-000315", "Nurse XY", "Yes", "Example medicine: rash", "Yes", "Yes"],
  ["DGHSM3", "PCIREG3"])
r("MOM.3_Record_04_decision_support_resource_availability_annual_review", 3, 4, "Prescribing Guides and References: Check Record",
  "MOM.3.d",
  ["Each time the medicine committee checks that the guides and references doctors need for prescribing (the approved medicine list, treatment guidelines and drug reference books) are at hand and up to date."],
  ["Date", "Guide or reference checked", "Where it is kept", "Up to date (Yes / No)", "Gap found", "Action", "Checked by"],
  ["06-09-2026", "Approved medicine list with notes", "Pharmacy counter and each ward", "Yes", "None", "None",
   "Medicine committee chair"], ["DGHSM3", "PCIREG3", "NCCVERB"])
r("MOM.3_Record_05_verbal_order_readback_countersignature_log", 3, 5, "Spoken Orders: Read-Back and Countersign Log",
  "MOM.3.e",
  ["Each spoken order, who took it, that it was read back, and when the doctor countersigned."],
  ["Date and time", "Patient ID", "Order (medicine, dose, route, how often)", "Doctor who gave it", "Taken by",
   "Read back and confirmed (Yes / No)", "Countersigned on"],
  ["07-09-2026, 02:05", "SH-000320", "Example medicine, 1 vial, IV, once", "Dr XY", "Nurse AB", "Yes",
   "07-09-2026, 08:00"], ["DGHSM3", "NCCVERB"])
r("MOM.3_Record_06_quarterly_prescription_audit_report", 3, 6, "Prescription Audit Report", "MOM.3.f",
  ["Each check of a sample of prescriptions: how many were looked at and how many met each point."],
  ["Date of check", "Area (in-patient / out-patient / emergency)", "Prescriptions looked at",
   "Met all required details", "Allergy entry present", "Generic name used", "On the approved medicine list",
   "Checked by"],
  ["30-09-2026", "Out-patient", "Example count", "Example count", "Example count", "Example count",
   "Example count", "AB"], ["DGHSM3", "NMC2002", "PCIREG3"])
r("MOM.3_Record_07_prescription_audit_capa_log", 3, 7, "Audit Action Log", "MOM.3.g",
  ["Each action decided from a prescription audit, who owns it, and when it was closed."],
  ["Date decided", "Problem found", "Action", "Owner", "Due date", "Status", "Closed on"],
  ["05-10-2026", "Allergy entry missing in some out-patient prescriptions", "Teach doctors and nurses",
   "Pharmacist in charge", "30-10-2026", "Open", "Not yet"], ["DGHSM3"])
r("MOM.3_Record_08_medication_reconciliation_record", 3, 8, "Home Medicines Matching Record", "MOM.3.h",
  ["For each patient: the list of medicines taken at home, what the doctor decided for each (continue, change or stop), "
   "and the list of medicines given at discharge."],
  ["Date", "Patient ID", "Stage (admission / transfer / discharge)", "Medicine, dose, how often, route",
   "Continue / change / stop", "Reason", "List made by", "Doctor"],
  ["08-09-2026", "SH-000330", "Admission", "Example medicine, 5 mg, once a day, by mouth", "Continue",
   "Still needed", "Nurse XY", "Dr XY"], ["WHOH5", "DGHSM3"])
