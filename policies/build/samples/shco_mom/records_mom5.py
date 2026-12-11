# -*- coding: utf-8 -*-
"""MOM.5 records. Same tuple layout as records_mom3.py. Example rows are training only."""
R = []


def r(name, s, n, title, codes, shows, cols, example, refs):
    R.append((name, s, n, title, codes, shows, cols, example, refs))


r("MOM.5_Record_01_dispensing_log_final_check_record", 5, 1, "Dispensing and Final Check: Record", "MOM.5.a",
  ["Each dispensing, with the final check of medicine, label and quantity against the prescription."],
  ["Date and time", "Patient ID", "Medicine, strength and form", "Quantity", "Expiry date",
   "Final check done (yes or no)", "Dispensed by"],
  ["08-09-2026, 10:10", "SH-000320", "Tablet X 500 mg", "10", "03-2028", "Yes", "AB"],
  ["PCIREG4", "DRSUB", "DGHSM5"])
r("MOM.5_Record_02_recall_register", 5, 2, "Recall Register", "MOM.5.b",
  ["Each recall notice, the stock found and what was done."],
  ["Date notice received", "Medicine, batch and manufacturer", "Stock found in pharmacy", "Stock found in wards",
   "Doctors and nurses told on", "Action taken (returned or discarded) and date", "Closed by"],
  ["09-09-2026", "Medicine Y, batch B123", "20 strips", "5 strips", "09-09-2026", "Returned to supplier, 11-09-2026",
   "AB"], ["CDSCOREC"])
r("MOM.5_Record_03_near_expiry_review_action_record", 5, 3, "Near-Expiry Stock: Review and Action Record",
  "MOM.5.c",
  ["Each review of stock near expiry, and the action decided."],
  ["Date of review", "Area (pharmacy or ward)", "Medicine and batch", "Expiry date", "Quantity",
   "Action (use first, return, discard)", "Reviewed by"],
  ["10-09-2026", "Ward 2", "Medicine Z, batch C45", "10-2026", "12 vials", "Use first", "AB"], ["DGHSM5"])
r("MOM.5_Record_04_labelling_verification_audit", 5, 4, "Label Check: Record", "MOM.5.d",
  ["Each check of a sample of dispensed medicines, to see that the label carries what the hospital requires."],
  ["Date", "Patient ID", "Medicine", "Label complete (yes or no)", "What was missing", "Put right at", "Checked by"],
  ["11-09-2026", "SH-000322", "Tablet X 500 mg", "No", "Expiry date missing", "11:20", "AB"],
  ["PCIREG4", "DGHSM5"])
r("MOM.5_Record_05_high_risk_independent_verification_log", 5, 5, "High-Risk Orders: Second Check Log", "MOM.5.e",
  ["Each order for a high-risk medicine, with the two people who checked it before dispensing."],
  ["Date and time", "Patient ID", "High-risk medicine and dose", "First checker", "Second checker",
   "Agreed (yes or no)", "Action if not agreed"],
  ["12-09-2026, 08:30", "SH-000325", "Medicine H, 10 mg", "AB", "CD", "Yes", ""],
  ["WHOHR", "WHOLASA", "DGHSM5"])
r("MOM.5_Record_06_medication_return_disposition_register", 5, 6, "Medicines Returned to the Pharmacy: Register",
  "MOM.5.f",
  ["Each medicine returned to the pharmacy, why it came back and what happened to it."],
  ["Date", "Ward", "Patient ID", "Medicine and quantity", "Reason for return",
   "Put back in stock, returned to supplier or discarded", "Decided by"],
  ["13-09-2026", "Ward 2", "SH-000326", "Medicine X, 5 tablets", "Order stopped", "Discarded", "AB"], [])
r("MOM.5_Record_07_dispensing_stop_work_log", 5, 7, "Dispensing Not Done: Log", "MOM.5.a to MOM.5.f",
  ["Each time dispensing was stopped because a check could not be done, and what was decided."],
  ["Date and time", "Patient ID", "Medicine", "Why dispensing was stopped", "Prescriber told at",
   "Outcome", "Pharmacist"],
  ["14-09-2026, 16:00", "SH-000330", "Medicine H, 10 mg", "Second checker not available", "16:05",
   "Dispensed at 16:40 after check", "AB"], ["PCIREG4"])
