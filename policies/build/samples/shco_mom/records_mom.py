# -*- coding: utf-8 -*-
"""MOM.1 records. (file, standard, number, title, codes, shows, columns, example, refs)."""
R = []


def r(name, s, n, title, codes, shows, cols, example, refs):
    R.append((name, s, n, title, codes, shows, cols, example, refs))


r("MOM.1_Record_01_formulary_review_revision_log", 1, 1, "Approved Medicine List: Review and Changes", "MOM.1.a",
  ["Each time the hospital's approved medicine list (the formulary) is reviewed, and each medicine added or removed, with the reason."],
  ["Date of review", "Medicine added or removed", "Reason", "Service it supports", "Version of the approved list issued",
   "Decided by"],
  ["03-08-2026", "Added: amoxicillin-clavulanate tablet", "New day-care surgery service", "Day care",
   "Version 2", "AB"], ["NLEM", "JFMPC"])
r("MOM.1_Record_02_committee_meeting_minutes", 1, 2, "Medicine Committee Meeting Record", "MOM.1.b",
  ["Each meeting: who came, what was decided, who will act and by when."],
  ["Date of meeting", "Members present", "Item discussed", "Decision", "Action by (name)", "Finish by", "Status"],
  ["10-08-2026", "Chair, pharmacist, nurse, doctor", "Prescriptions outside the approved list", "Teach doctors about the "
   "approved list", "Pharmacist in charge", "10-09-2026", "Open"], ["WHODTC"])
r("MOM.1_Record_03_non_formulary_acquisition_register", 1, 3, "Medicine Not on the Approved List: Request Register",
  "MOM.1.c",
  ["Each request for a medicine that is not on the hospital's approved medicine list (the formulary): who asked, why, the decision and who made it, and whether it "
   "was urgent."],
  ["Date requested", "Patient ID", "Medicine and strength", "Quantity needed", "Requested by (name and role)",
   "Ward or department", "Why the approved-list medicines will not do", "Urgent (Yes / No)",
   "Decision (Approved / Refused) and by whom", "Decision written on"],
  ["12-08-2026", "SH-000231", "Example medicine B, 100 mg", "10 tablets", "Dr XY, treating doctor", "Ward 2",
   "Approved-list medicine A caused a rash in this patient. No other medicine on the approved list treats this condition.", "No",
   "Approved, AB (pharmacist in charge)", "12-08-2026"], ["DRULES"])
r("MOM.1_Record_04_after_hours_withdrawal_reconciliation_log", 1, 4, "Night Stock: Withdrawal and Next-Day Check",
  "MOM.1.d",
  ["Each medicine taken from the night stock when the pharmacy was closed, and the pharmacist's check the next "
   "working day."],
  ["Date and time", "Patient ID", "Medicine and amount", "Taken by", "Doctor's order seen (Yes / No)",
   "Checked by pharmacist on", "Difference found (Yes / No)"],
  ["14-08-2026, 01:10", "SH-000240", "Example medicine, 1 vial", "Nurse XY", "Yes", "14-08-2026", "No"], [])
r("MOM.1_Record_05_implant_device_committee_approval_register", 1, 5, "Implant and Device Approval Register",
  "MOM.1.e",
  ["Each implant or device the medicine committee has approved, its use, its supplier and the proof of licence seen."],
  ["Name and model", "Used for", "Supplier", "Proof of licence or registration seen (Yes / No)", "Approved on",
   "Approved by"],
  ["Example hip implant, model X", "Hip replacement", "Example Supplier Pvt. Ltd.", "Yes", "05-08-2026", "AB"],
  ["MDRFAQ", "MDR"])
r("MOM.1_Record_06_off_formulary_prescription_log", 1, 6, "Prescriptions Outside the Approved List: Log", "MOM.1.f",
  ["Each prescription for a medicine that is not on the approved medicine list (the formulary), the doctor's reason and what the medicine committee did."],
  ["Date", "Patient ID", "Medicine", "Doctor", "Reason given", "Pharmacist told the doctor (Yes / No)",
   "Medicine committee action"],
  ["18-08-2026", "SH-000252", "Example medicine, 500 mg", "Dr XY", "Culture showed the listed medicines will "
   "not work", "Yes", "Accepted; reviewed at next meeting"], ["PCIREG"])
