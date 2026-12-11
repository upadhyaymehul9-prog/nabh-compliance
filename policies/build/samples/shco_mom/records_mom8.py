# -*- coding: utf-8 -*-
"""MOM.8 records. Same tuple layout as records_mom3.py. Example rows are training only."""
R = []


def r(name, s, n, title, codes, shows, cols, example, refs):
    R.append((name, s, n, title, codes, shows, cols, example, refs))


r("MOM.8_Record_01_written_procedure_training_record", 8, 1, "Teaching on Narcotics, Chemotherapy and Radioactive "
  "Agents: Record", "MOM.8.a",
  ["Each teaching session on the written steps for these medicines, and who attended."],
  ["Date", "Topic", "Taught by", "Name of person taught", "Role", "Signature of person taught", "Checked by"],
  ["20-09-2026", "Storing and issuing narcotic drugs", "AB", "CD", "Staff nurse", "CD", "XY"],
  ["DGHSM8", "NIOSH"])
r("MOM.8_Record_02_authorised_prescriber_verification_log", 8, 2, "Doctors Who May Prescribe These Medicines: List",
  "MOM.8.b",
  ["Each doctor who may prescribe narcotic drugs and psychotropic substances."],
  ["Name", "Registration number", "Medicines allowed", "Allowed from", "Removed on", "Checked against the rules "
   "by", "Date checked"],
  ["Dr XY", "«as on certificate»", "«as the hospital decides»", "01-09-2026", "", "AB", "01-09-2026"],
  ["NDPS", "NMC113"])
r("MOM.8_Record_03_shift_change_register_reconciliation", 8, 3, "Stock Count at Change of Shift: Register", "MOM.8.c",
  ["Each count of the stock against the register at a change of shift."],
  ["Date and time", "Medicine and strength", "Stock by register", "Stock counted", "Difference",
   "Handed over by", "Taken over by"],
  ["21-09-2026, 08:00", "Injection X 10 mg", "20", "20", "0", "AB", "CD"], ["DRX", "DGHSM8"])
r("MOM.8_Record_04_chemo_radioactive_preparation_administration_record", 8, 4,
  "Chemotherapy and Radioactive Agents: Preparation and Giving Record", "MOM.8.d",
  ["Each chemotherapy or radioactive agent prepared and given. Use only if the hospital uses these agents."],
  ["Date and time", "Patient", "Agent and dose", "Prepared by", "Given by", "Dose checked by",
   "Problem or misadministration"],
  ["22-09-2026, 10:00", "SH-000380", "Agent X, dose as ordered", "AB", "CD", "XY", "None"],
  ["NIOSH", "AERBSC2"])
r("MOM.8_Record_05_monthly_register_reconciliation_summary", 8, 5, "Monthly Register Check: Summary", "MOM.8.e",
  ["The monthly check of each register against the stock, and the result."],
  ["Month", "Register or area", "Medicine", "Stock by register", "Stock counted", "Difference",
   "Checked by (not the keeper)"],
  ["09-2026", "Main store", "Injection X 10 mg", "18", "18", "0", "EF"], ["DGHSM8"])
r("MOM.8_Record_06_stop_work_register_discrepancy_investigation_log", 8, 6, "Register Differences: Investigation Log",
  "MOM.8.e",
  ["Each difference between a register and the stock, what was found and what was decided."],
  ["Date found", "Medicine", "Difference", "What was found", "Told to medicine committee on", "Action decided",
   "Closed on"],
  ["30-09-2026", "Injection X 10 mg", "1 ampoule short", "Wasted dose not written", "01-10-2026",
   "Teaching on writing waste", "05-10-2026"], ["DGHSM8"])
