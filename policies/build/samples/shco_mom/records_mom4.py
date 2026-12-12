# -*- coding: utf-8 -*-
"""MOM.4 records. Same tuple layout as records_mom3.py. Example rows are training only."""
R = []


def r(name, s, n, title, codes, shows, cols, example, refs):
    R.append((name, s, n, title, codes, shows, cols, example, refs))


r("MOM.4_Record_01_authorised_prescriber_list_audit_sample", 4, 1, "List of People Who May Write Medication Orders",
  "MOM.4.a",
  ["Each person allowed to write medication orders, with the registration number and the date from which the "
   "person may write."],
  ["Name", "Role", "Registration number", "Council", "May write orders from", "Left or role changed on",
   "Entered by"],
  ["Dr XY", "Consultant physician", "«as on certificate»", "«State Medical Council»", "01-09-2026", "",
   "AB"], ["NMC113"])
r("MOM.4_Record_02_returned_order_log_wrong_location", 4, 2, "Orders Found in the Wrong Place: Log", "MOM.4.b",
  ["Each order found outside the fixed place, or without the patient's name and unique ID, and how it was put "
   "right."],
  ["Date and time", "Patient ID", "Where the order was found", "Problem (wrong place, name or ID missing)",
   "Sent back to doctor at", "Put right at", "Found by"],
  ["06-09-2026, 09:40", "SH-000312", "Nursing note page", "Written in nursing notes, not in the order section",
   "09:45", "10:05", "AB"], ["DGHSM4", "WHOS2"])
r("MOM.4_Record_03_returned_order_log_illegible_unsigned", 4, 3, "Orders That Cannot Be Read or Are Not Signed: Log",
  "MOM.4.c",
  ["Each order sent back because it could not be read, or was not signed, dated or timed."],
  ["Date and time", "Patient ID", "Prescriber", "Problem (cannot be read, no signature, no date, no time)",
   "Sent back to doctor at", "Put right at", "Found by"],
  ["06-09-2026, 14:10", "SH-000315", "Dr XY", "No time written", "14:15", "14:30", "AB"],
  ["DGHSM4", "NMC113", "NCCWRITE"])
r("MOM.4_Record_04_returned_order_log_incomplete_elements_abbreviation_list", 4, 4,
  "Orders With Missing Details: Log", "MOM.4.d",
  ["Each order sent back because the medicine, route, strength or how often was missing, or an abbreviation "
   "was used that is on the hospital's list of abbreviations not to use."],
  ["Date and time", "Patient ID", "Prescriber", "What was missing or wrong", "Sent back to doctor at",
   "Put right at", "Found by"],
  ["07-09-2026, 10:20", "SH-000318", "Dr XY", "Route not written", "10:25", "10:40", "AB"],
  ["PCIREG4", "NCCWRITE"])
r("MOM.4_Record_05_noncompliant_order_stop_work_log", 4, 5, "Orders Stopped Again and Again: Log", "MOM.4.a to MOM.4.d",
  ["Orders from the same source that are stopped more than once, and what the medicine committee decided."],
  ["Date", "Prescriber or area", "Number of orders stopped", "Main problem", "Told to medicine committee on",
   "Action decided", "Status"],
  ["10-09-2026", "Ward 2", "4", "Orders written in nursing notes", "12-09-2026", "Teaching for ward staff",
   "Open"], ["DGHSM4"])
