# -*- coding: utf-8 -*-
"""MOM.9 records. Same tuple layout as records_mom3.py. Example rows are training only."""
R = []


def r(name, s, n, title, codes, shows, cols, example, refs):
    R.append((name, s, n, title, codes, shows, cols, example, refs))


r("MOM.9_Record_01_implant_procurement_goods_receipt_register", 9, 1, "Implants: Goods-Receipt Register", "MOM.9.a",
  ["Each implant received, the seller and the checks made on arrival."],
  ["Date received", "Device, size", "Batch and serial number", "Seller and licence or certificate number",
   "Challan or memo number", "Checks passed (yes or no)", "Received by"],
  ["23-09-2026", "Implant X, size 5", "B456 / S789", "Seller P, «licence number»", "DC-101", "Yes", "AB"],
  ["MDR88"])
r("MOM.9_Record_02_implant_counselling_acknowledgement_record", 9, 2, "Telling the Patient About the Implant: Record",
  "MOM.9.b",
  ["Each time the patient and family were told about an implant and the precautions."],
  ["Date", "Patient ID", "Device", "What was explained (reason, what to expect, precautions)",
   "Told by", "Patient or family signature", "Language used"],
  ["23-09-2026", "SH-000390", "Implant X", "Reason, what to expect, care of the wound", "Dr XY", "Signed",
   "Gujarati"], [])
r("MOM.9_Record_03_implant_traceability_record", 9, 3, "Implants: Master Logbook", "MOM.9.c",
  ["One line for each implant, so that it can be traced to the patient."],
  ["Date", "Patient ID", "Device and size", "Batch and serial number", "Manufacturer and seller", "Surgeon",
   "Also written in patient record and discharge summary (yes or no)"],
  ["24-09-2026", "SH-000390", "Implant X, size 5", "B456 / S789", "Maker Q / Seller P", "Dr XY", "Yes"],
  ["MDR88"])
r("MOM.9_Record_04_monthly_implant_logbook_reconciliation_record", 9, 4, "Implants: Monthly Logbook Check",
  "MOM.9.c",
  ["The monthly check of the master logbook against the patients' records and the goods-receipt register."],
  ["Month", "Implants in logbook", "Found in patients' records", "Found in goods-receipt register", "Difference",
   "Action", "Checked by (not the keeper)"],
  ["09-2026", "6", "6", "6", "0", "None", "EF"], ["MDR88", "DGHSM9"])
