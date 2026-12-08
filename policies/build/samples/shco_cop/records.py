# -*- coding: utf-8 -*-
"""COP.1 to COP.4 records. (file, standard, number, title, codes, shows, columns, example, refs)."""
R = []
def r(name, s, n, title, codes, shows, cols, example, refs):
    R.append((name, s, n, title, codes, shows, cols, example, refs))

r("COP.1_Record_01_two_identifier_confirmation_log", 1, 1, "Patient Identification Check", "COP.1.a",
  ["Spot checks that two details are confirmed before care."],
  ["Date and time", "Patient ID", "Area", "Act of care", "Two details used", "Correct (Yes / No)", "Checked by"],
  ["03-08-2026, 10:00", "SH-000142", "Ward", "Blood sample", "Name and ID number", "Yes", "XY"], ["WHOID"])
r("COP.1_Record_02_applicable_law_list_review_log", 1, 2, "List of Applicable Laws", "COP.1.b",
  ["Laws that apply to our services, and when the list was checked."],
  ["Law or rule", "Service it applies to", "Licence or registration No.", "Valid until", "Reviewed on", "Reason for review", "Reviewed by"],
  ["PC-PNDT Act, 1994", "Ultrasound", "Example 123", "31-03-2029", "05-04-2026", "Yearly review", "AB"], ["H2", "PNDT"])
r("COP.1_Record_03_clinical_protocol_register", 1, 3, "Clinical Guideline Register", "COP.1.c",
  ["Guidelines in use, with source and date."],
  ["Guideline or condition", "Source", "Version and date", "Areas holding it", "In use or withdrawn", "Approved by"],
  ["Triage (example)", "WHO triage tool", "Current WHO version, 01-2026", "Emergency", "In use", "AB"], ["H2"])
r("COP.1_Record_04_cross_setting_consistency_audit", 1, 4, "Same Care Check Across Areas", "COP.1.d",
  ["Areas that treat the same condition use the same guideline."],
  ["Date", "Condition or guideline", "Areas checked", "Same version (Yes / No)", "Difference found", "Action and closed date", "Checked by"],
  ["10-08-2026", "Fever care", "OPD, Ward", "No", "OPD had old copy", "Replaced, 10-08-2026", "XY"], [])
r("COP.1_Record_05_telemedicine_consultation_log", 1, 5, "Telemedicine Consultation Log", "COP.1.e",
  ["Each remote consultation is identified, consented and recorded."],
  ["Date and time", "Patient ID", "Doctor and registration No.", "Consent (implied / explicit)", "Video, audio or text", "Prescription sent (Yes / No)", "Called for in-person visit (Yes / No)"],
  ["12-08-2026, 16:00", "SH-000150", "Dr AB, Example 456", "Implied", "Video", "Yes", "No"], ["TELE"])
r("COP.2_Record_01_emergency_area_signage_log", 2, 1, "Emergency Signage Check", "COP.2.a",
  ["The emergency area can be found easily."],
  ["Date", "Seen from entrance (Yes / No)", "Languages", "Way clear for stretcher (Yes / No)", "Problem and action", "Checked by"],
  ["01-08-2026", "Yes", "Gujarati, English", "Yes", "None", "XY"], ["H2"])
r("COP.2_Record_02_mlc_register", 2, 2, "Medico-Legal Case Register", "COP.2.b",
  ["Medico-legal cases are treated first and recorded. Keep this register locked and confidential."],
  ["Date and time of arrival", "MLC No.", "Patient name or ID", "Brought by", "Nature of case", "Treatment started at", "Police informed (date, time, to whom)", "Doctor and signature"],
  ["02-08-2026, 21:10", "MLC-012", "Example Patient H", "Ambulance", "Road accident", "21:10", "21:40, Example Police Station", "Dr AB"], ["BNSS", "KATARA"])
r("COP.2_Record_03_triage_log", 2, 3, "Emergency Triage Log", "COP.2.c",
  ["Colour: Red (see at once), Yellow (see soon), Green (can wait)."],
  ["Date and time", "Patient ID", "Age", "Triage colour", "Sign that decided it", "Seen by doctor at", "Triage by"],
  ["02-08-2026, 09:05", "SH-000160", "45 y", "Yellow", "Moderate pain", "09:25", "Nurse XY"], ["IITT"])
r("COP.2_Record_04_waiting_reassessment_log", 2, 4, "Waiting Patient Check", "COP.2.d",
  ["Waiting patients are checked again."],
  ["Date and time", "Patient ID", "Triage colour", "Vital signs", "Worse (Yes / No)", "Action", "Checked by"],
  ["02-08-2026, 09:20", "SH-000160", "Yellow", "Pulse 92, SpO2 97%", "No", "Continue to wait", "Nurse XY"], ["IITT"])
r("COP.2_Record_05_disposition_discharge_note_register", 2, 5, "Emergency Outcome and Discharge Note", "COP.2.e",
  ["The outcome of each visit is written and a note is given."],
  ["Date and time", "Patient ID", "Outcome (admit, home, transfer, left, died)", "Note given (Yes / No)", "Referred to", "Urgent-care advice given (Yes / No)", "Doctor"],
  ["02-08-2026, 11:00", "SH-000160", "Home", "Yes", "Not applicable", "Yes", "Dr AB"], ["H2"])
r("COP.2_Record_06_emergency_qa_log", 2, 6, "Emergency Quality Review", "COP.2.f",
  ["Measures are reviewed and acted on."],
  ["Month", "Measure", "Our aim", "Result", "Reviewed by", "Action", "Closed (date)"],
  ["08-2026", "Arrival to doctor, yellow patients", "Example: 30 minutes", "24 minutes", "Quality team", "None", "Not needed"], [])
r("COP.2_Record_07_brought_dead_death_within_minutes_register", 2, 7, "Dead on Arrival and Early Death Register", "COP.2.g",
  ["Each death on or soon after arrival is recorded and reviewed."],
  ["Date and time of arrival", "Patient name or ID", "Dead on arrival or died later", "Time declared", "Medico-legal (Yes / No)", "Police informed", "Registrar informed on", "Reviewed on"],
  ["04-08-2026, 02:15", "Example Patient J", "Dead on arrival", "02:20", "Yes", "02:35", "05-08-2026", "10-08-2026"], ["MCCD"])
r("COP.2_Record_08_ambulance_readiness_checklist", 2, 8, "Ambulance Daily Check", "COP.2.i",
  ["The ambulance is fit, equipped and has medicines in date."],
  ["Date and time", "Vehicle and papers valid (Yes / No)", "Oxygen level", "Suction and resuscitation set (Yes / No)", "Medicines in date (Yes / No)", "Defect and action", "Checked by"],
  ["05-08-2026, 08:00", "Yes", "Full", "Yes", "Yes", "None", "XY"], ["AIS125", "H2"])
r("COP.2_Record_09_ambulance_transit_treatment_run_sheet", 2, 9, "Ambulance Run Sheet", "COP.2.h to COP.2.j",
  ["Treatment on the way and handover."],
  ["Date and time", "Patient ID", "From and to", "Call to emergency area at", "Vital signs on the way", "Treatment given", "Handed over to and time"],
  ["05-08-2026, 14:00", "SH-000170", "Village to our hospital", "14:05", "BP 100/70, SpO2 94%", "Oxygen", "Dr AB, 14:30"], ["KUL"])
r("COP.2_Record_10_disaster_epidemic_plan_drill_log", 2, 10, "Disaster Drill and Plan Review", "COP.2.k",
  ["Drills are held and the plan is improved."],
  ["Date", "Type (table-top, casualty, evacuation, real event)", "Scenario", "Who took part", "Gaps found", "Plan revised on", "Recorded by"],
  ["15-08-2026", "Table-top", "Bus accident", "Doctors, nurses, front desk", "Phone list old", "18-08-2026", "XY"], ["NDMA"])
r("COP.3_Record_01_resuscitation_call_response_log", 3, 1, "Resuscitation Call Log", "COP.3.a",
  ["The team can be called and arrives at any hour."],
  ["Date", "Place", "Called at", "Team arrived at", "Responders", "All roles filled (Yes / No)", "Entry by"],
  ["06-08-2026", "General ward", "03:10", "03:12", "Dr AB, Nurse CD, Nurse EF", "Yes", "XY"], [])
r("COP.3_Record_02_resuscitation_event_record", 3, 2, "Resuscitation Event Record (one line per action)", "COP.3.b",
  ["What was done, when and by whom. Write the patient name, ID, leader and recorder at the top of the sheet."],
  ["Time", "Pulse and rhythm", "CPR (Yes / No)", "Shock (energy)", "Medicine, dose, route", "Airway", "Remarks and outcome"],
  ["03:12", "No pulse", "Yes", "Example: not shockable", "As per chart", "Bag and mask", "Example only"], ["CCLS"])
r("COP.3_Record_03_resuscitation_kit_checklist", 3, 3, "Emergency Trolley Check", "COP.3.c",
  ["The trolley is complete and ready."],
  ["Date and shift", "Area", "Airway items", "Suction and oxygen", "Defibrillator tested", "Medicines in date", "Missing item and action", "Checked by"],
  ["06-08-2026, morning", "Ward", "Yes", "Yes", "Yes", "Yes", "None", "XY"], ["H2"])
r("COP.3_Record_04_post_event_analysis_capa_log", 3, 4, "Resuscitation Review and Actions", "COP.3.d",
  ["Every event is reviewed and actions are completed."],
  ["Date of event", "Patient ID", "Outcome", "Review date and members", "Gaps found", "Action, owner, due date", "Closed (date)"],
  ["06-08-2026", "SH-000142", "Heart restarted", "09-08-2026, Dr AB, Nurse CD", "Trolley wheel stuck", "Repair, XY, 12-08-2026", "11-08-2026"], [])
r("COP.4_Record_01_nursing_entry_audit_log", 4, 1, "Nursing Record Check", "COP.4.a",
  ["Nursing care is recorded and linked to the care plan."],
  ["Date", "Patient ID", "Entries timed and signed", "Matches care plan", "Copied without checking", "Action", "Checked by"],
  ["20-08-2026", "SH-000142", "Yes", "Yes", "No", "None", "XY"], ["H2"])
r("COP.4_Record_02_nursing_assignment_record", 4, 2, "Nursing Assignment Sheet", "COP.4.b",
  ["Patients are given to nurses according to need and skill."],
  ["Date and shift", "Patient ID and bed", "How sick (stable, watch, serious)", "Nurse", "Registration checked (Yes / No)", "Supervisor", "Assigned by"],
  ["20-08-2026, night", "SH-000142, bed 4", "Watch", "Nurse CD", "Yes", "Not needed", "Sister AB"], ["INCODE"])
r("COP.4_Record_03_nursing_equipment_shortfall_log", 4, 3, "Nursing Equipment Shortage Log", "COP.4.c",
  ["Shortages and faults are reported and solved."],
  ["Date", "Area", "Equipment", "Problem", "Reported to", "Action", "Solved on"],
  ["20-08-2026", "Ward", "Pulse oximeter", "Probe broken", "Store in-charge", "Replaced", "21-08-2026"], [])
r("COP.4_Record_04_nursing_cpg_register", 4, 4, "Nursing Guideline Register", "COP.4.d",
  ["Current nursing guidelines and staff training."],
  ["Guideline", "Source", "Version and date", "Areas", "Staff trained on", "Old copies removed (Yes / No)", "By"],
  ["Pressure sore prevention", "Example source", "1, 08-2026", "Ward", "22-08-2026", "Yes", "Sister AB"], ["INCODE"])
