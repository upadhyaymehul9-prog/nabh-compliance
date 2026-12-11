# -*- coding: utf-8 -*-
"""MOM.2 records. Same tuple layout as records_mom.py. Example rows are training only and carry no real figures."""
R = []


def r(name, s, n, title, codes, shows, cols, example, refs):
    R.append((name, s, n, title, codes, shows, cols, example, refs))


r("MOM.2_Record_01_storage_temperature_inspection_log", 2, 1, "Storage Condition Check Log", "MOM.2.a",
  ["Each check of a place that keeps medicines that need a set condition, such as cold storage, and what was done "
   "when a reading was outside the label."],
  ["Date and time", "Storage place", "Condition on the label", "Reading or check", "Within the label (Yes / No)",
   "Action taken", "Checked by"],
  ["20-08-2026, 09:00", "Pharmacy refrigerator", "As written on the label", "Example reading", "Yes", "None", "AB"],
  ["DGHSM", "DRSTORE"])
r("MOM.2_Record_02_monthly_stock_count_reconciliation_record", 2, 2, "Stock Count and Register Check", "MOM.2.b",
  ["Each count of stock compared with the stock register (the book or sheet that shows how much of each medicine should be there), and the reason for any difference."],
  ["Date", "Place (pharmacy or ward)", "Medicine and strength", "Count in hand", "Count in stock register",
   "Difference", "Reason found", "Checked by"],
  ["21-08-2026", "Pharmacy", "Example medicine, 500 mg tablet", "100", "100", "0", "None", "AB"],
  ["DGHSM"])
r("MOM.2_Record_03_high_risk_lasa_list_safeguard_inspection", 2, 3, "High-Risk and Look-Alike Lists: Approval "
  "and Safeguard Check", "MOM.2.c",
  ["Each approval or review of the hospital's two lists (high-risk medicines, and look-alike or sound-alike medicines), and each check that the safeguards for them are in place in the store."],
  ["Date", "List (high-risk / look-alike)", "Approved or reviewed by", "Safeguard checked",
   "In place (Yes / No)", "Action taken", "Checked by"],
  ["22-08-2026", "Look-alike list", "Medicine committee chair", "Bins kept apart, bold labels", "Yes", "None",
   "Pharmacist"], ["DGHSM", "WHOLASA", "WHOHR"])
r("MOM.2_Record_04_high_risk_outside_pharmacy_approval_audit_log", 2, 4, "High-Risk Medicines Outside the "
  "Pharmacy: Approval and Check", "MOM.2.d",
  ["Each area approved to keep a high-risk medicine, the medicine, why it is needed there, and each check."],
  ["Date", "Area", "High-risk medicine kept", "Why it is needed there", "Approved by medicine committee on",
   "Safeguards seen (Yes / No)", "Checked by"],
  ["23-08-2026", "Example emergency area", "Example medicine", "Needed for an emergency in this area",
   "20-08-2026", "Yes", "Pharmacist"], ["DGHSM", "WHOHR"])
r("MOM.2_Record_05_emergency_medication_layout_uniformity_verification", 2, 5, "Emergency Cart and Tray: Layout "
  "Check", "MOM.2.e",
  ["Each check of an emergency cart or tray against its master layout (the fixed plan of what goes where) and the approved list of emergency medicines."],
  ["Date", "Cart or tray (place)", "Matches master layout (Yes / No)", "Matches the approved emergency medicines list (Yes / No)",
   "Difference found", "Corrected on", "Checked by"],
  ["24-08-2026", "Example ward, tray 1", "Yes", "Yes", "None", "Not needed", "Pharmacist"], ["DGHSM"])
r("MOM.2_Record_06_daily_emergency_medication_checklist_replenishment_log", 2, 6, "Emergency Medicines: Check "
  "and Refill Log", "MOM.2.f",
  ["Each check of the emergency medicines, each item used, and when it was refilled."],
  ["Date and time", "Cart or tray (place)", "All items present (Yes / No)", "None expired, seals whole (Yes / No)",
   "Item used or missing", "Refill asked on", "Refilled on", "Checked by"],
  ["25-08-2026, 08:00", "Example ward, tray 1", "No", "Yes", "Example medicine, 1 ampoule used",
   "25-08-2026", "25-08-2026", "Nurse XY"], ["DGHSM"])
r("MOM.2_Record_07_medication_quarantine_log_stop_work", 2, 7, "Medicines Not Fit for Use: Log", "MOM.2.a, MOM.2.f",
  ["Each medicine found expired, damaged or kept outside the label's conditions, and what was done."],
  ["Date and time", "Medicine and batch", "Reason (expired / damaged / seal broken / wrong storage)", "Found by",
   "Whom told", "Moved to the marked place (Yes / No)", "Pharmacist decision"],
  ["26-08-2026, 10:30", "Example medicine, batch EX1", "Expired", "Nurse XY", "Pharmacist in charge", "Yes",
   "Return to supplier or discard under waste policy"], ["PCIREG2", "DGHSM"])
