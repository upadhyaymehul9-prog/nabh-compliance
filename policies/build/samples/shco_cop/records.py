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

# ---- COP.5 to COP.9 ----
def x(s, n, slug, title, codes, shows, cols, ex, refs):
    r(f"COP.{s}_Record_{n:02d}_{slug}", s, n, title, codes, [shows], cols.split("|"), ex.split("|"), refs)

x(5,1,"transfusion_scope_licence_register","Transfusion Scope and Licence Register","COP.5.a",
  "Components, areas, source blood centre and approvals.",
  "Component|Areas where given|Source blood centre|Licence or approval No.|Valid until|Checked by and date",
  "Red cells|ICU, theatre|Example Blood Centre|Example 123|31-03-2028|AB, 01-04-2026",["BLOODSTD"])
x(5,2,"bedside_identity_administration_record","Bedside Check and Transfusion Record","COP.5.b",
  "Two-person bedside check and observations for each unit. Readings: pulse, BP, temperature, breathing rate.",
  "Patient name and ID|Component and donation No.|Checked by two persons (names)|Start and end time, volume|Readings before|Readings at 15 min|Readings at end|Reaction (Yes / No)",
  "Example A, SH-000170|Red cells, EX-4411|Nurse XY, Dr AB|10:00 to 12:30, 280 ml|82, 120/80, 37.0, 18|86, 118/78, 37.0, 18|80, 122/80, 36.9, 17|No",["BLOODSTD"])
x(5,3,"rational_use_indication_log","Reason for Transfusion Log","COP.5.c",
  "The reason for each request and whether another treatment was thought of.",
  "Date|Patient ID|Component and units|Hb or platelet count|Clinical reason|Other treatment considered|Requested by|Issued or not",
  "03-08-2026|SH-000170|Red cells, 1|Hb 6.5 g/dl|Bleeding, symptoms|Not possible in time|Dr AB|Issued",["TMM"])
x(5,4,"transfusion_donation_consent_record","Consent Register: Transfusion and Donation","COP.5.d",
  "Written consent was taken before the act. The signed form is filed separately.",
  "Date and time|Patient or donor ID|Transfusion or donation|Signed by (relation)|Language|Agreed or refused|If emergency without consent, reason|Taken by",
  "03-08-2026, 09:30|SH-000170|Transfusion|Self|Gujarati|Agreed|-|Dr AB",["BLOODSTD"])
x(5,5,"emergency_availability_time_log","Emergency Blood Time Log","COP.5.e",
  "Time taken to get blood in emergencies, against our set time.",
  "Request date and time|Patient ID|Component|Set time|Time blood reached|Met (Yes / No)|Released before tests done (Yes / No)|If missed, action",
  "05-08-2026, 02:10|SH-000175|Red cells|60 min|02:55|Yes|No|-",["BLOODSTD"])
x(5,6,"post_transfusion_reaction_analysis_log","Post-Transfusion and Reaction Review","COP.5.f",
  "Every unit's form came back, and every reaction was studied.",
  "Date and unit No.|Patient ID|Form returned (Yes / No)|Reaction and type|Work-up done|Reported to HvPI (date)|Reviewed by committee (date)|Action, owner, due date",
  "06-08-2026, EX-4412|SH-000176|Yes|Fever, febrile reaction|Group repeat, cross-match|08-08-2026|10-09-2026|Remind staff of 15-minute check, XY, 20-09-2026",["TRRF","TMM"])

x(6,1,"admission_discharge_bed_shortage_log","ICU Admission, Discharge and Bed Shortage Log","COP.6.a",
  "Each decision and the criterion used.",
  "Date and time|Patient ID|Admit, discharge or no bed|Criterion used|If no bed, what was done|Decided by",
  "07-08-2026, 23:00|SH-000180|Admit|Needs breathing support|-|Dr AB",["ICU"])
x(6,2,"staffing_equipment_adequacy_log","ICU Staff and Equipment Check","COP.6.b",
  "Staff and equipment are checked every shift.",
  "Date and shift|Patients|Doctor on duty|Nurses on duty|Equipment out of order|Action|Checked by",
  "07-08-2026, Night|4|Dr AB|2|1 infusion pump|Spare used|Nurse XY",["ICU"])
x(6,3,"infection_control_practice_compliance_log","ICU Infection Control Check","COP.6.c",
  "Spot checks of infection control practices.",
  "Date and time|Staff group|Practice checked|Followed (Yes / No)|Gap seen|Action and informed to|Checked by",
  "08-08-2026, 11:00|Nurse|Hand cleaning before contact|No|Missed once|Told at once, infection control nurse|XY",["NCDC"])
x(6,4,"qa_programme_indicator_review_log","ICU Quality Indicator Review","COP.6.d",
  "Indicators measured, reviewed and acted on.",
  "Month|Indicator|Numerator|Denominator|Result|Reviewed by and date|Action, owner, due date|Closed (date)",
  "July 2026|Catheter urinary infection|1|90 catheter days|11.1 per 1000|ICU team, 05-08-2026|Daily need check, XY, 15-08-2026|20-08-2026",["NCDC"])
x(6,5,"periodic_counselling_log","ICU Family Counselling Record","COP.6.e",
  "Counselling given at set times and on changes.",
  "Date and time|Patient ID|Who attended (relation)|Topics and main points|Questions or wishes|Counselled by|Family signature|Next planned",
  "08-08-2026, 12:00|SH-000180|Wife|Condition, plan, cost|Wants second opinion|Dr AB|Signed|09-08-2026",[])
x(6,6,"end_of_life_decision_record","End-of-Life Decision Register","COP.6.f",
  "Dates of each legal step. Keep confidential. Brain-stem death is certified on Form 10, filed with the patient record.",
  "Patient ID|Advance directive (Yes / No)|Family consent in writing (date)|Primary Board members and date|Secondary Board members and date|Magistrate informed (date)|Decision and comfort plan|Recorded by",
  "SH-000181|No|10-08-2026|Dr AB, Dr CD, Dr EF; 11-08-2026|Dr GH, Dr IJ, Dr KL; 12-08-2026|12-08-2026|Withdraw ventilator; pain relief|Dr AB",["CC23","RANA","BSD"])

x(7,1,"obstetric_scope_sex_determination_log","Obstetric Scope and PC-PNDT Check","COP.7.a",
  "Checks that services match the written scope and that no sex disclosure takes place.",
  "Date|What was checked|Finding|Birth reports pending (No.)|Action|Checked by",
  "01-08-2026|Display board, PC-PNDT forms|All in order|0|-|AB",["PNDT","PNDTR","RBD"])
x(7,2,"high_risk_identification_referral_log","High-Risk Pregnancy Register","COP.7.b",
  "High-risk cases and what was decided.",
  "Date|Patient ID|Weeks of pregnancy|Risk found|Managed here or referred|Referred to|Decided by|Follow-up",
  "02-08-2026|SH-000190|30|BP 150/100|Referred|Example Medical College|Dr AB|Called on 04-08-2026",["SBA","STWANC"])
x(7,3,"antenatal_maternal_nutrition_record","Antenatal Nutrition Record","COP.7.c",
  "Nutrition checked at each antenatal visit.",
  "Visit date|Patient ID|Weeks|Weight (kg)|Hb (g/dl)|Diet history (main points)|Advice and supplements|Recorded by",
  "02-08-2026|SH-000191|20|54|9.8|2 meals, little green food|Iron and folic acid, diet advice|Nurse XY",["SBA"])
x(7,4,"perinatal_postnatal_monitoring_record","Early Warning Record: Mother","COP.7.d",
  "One row per set of observations. Use the partograph also, in active labour. One red or two yellows: call the doctor.",
  "Date and time|Stage|Breathing rate|SpO2|Temp|BP|Heart rate|Response|Bleeding and womb|Yellow / red|Action|By",
  "03-08-2026, 14:00|After birth|18|98|36.8|116/76|84|Alert|Normal, firm|None|-|XY",["MEOWS","SBA"])
x(7,5,"neonatal_backup_birth_registration_log","Birth, Newborn Support and Registration Log","COP.7.e",
  "Who was present for the baby, and that the birth was reported.",
  "Birth date and time|Mother ID|High-risk (Yes / No)|Newborn-trained person present|Resuscitation needed|Baby's outcome|Identity band matched|Birth reported (date)",
  "03-08-2026, 13:40|SH-000192|Yes|Dr CD|Bag and mask|With mother|Yes|05-08-2026",["NSSK","RBD"])

x(8,1,"paediatric_neonatal_scope_referral_log","Newborn and Child Referral Log","COP.8.a",
  "Children who needed care outside our scope.",
  "Date and time|Patient ID|Age|Need|Stabilised by|Referred to|Transport|Decided by",
  "04-08-2026, 08:00|SH-000200|2 days|Severe breathing difficulty|Dr CD|Example Newborn Unit|Ambulance with nurse|Dr CD",["FBNC"])
x(8,2,"neonatal_guideline_care_record","Newborn Care Record","COP.8.b",
  "Newborn care given by the guideline we follow.",
  "Date and time|Baby ID|Weight (g)|Temperature|Breathing|Feeding|Level of care|Referral sign (Yes / No)|Recorded by",
  "04-08-2026, 10:00|SH-000201|2800|36.8|44|Breastfeeding|Corner and ward|No|Nurse XY",["FBNC","NSSK"])
x(8,3,"age_specific_competency_assignment_log","Child Care Competency and Duty Log","COP.8.c",
  "Competent staff were on duty, or cover was arranged.",
  "Date and shift|Staff name|Age group|Training and date|Competence checked by|Cover if none|Assigned by",
  "05-08-2026, Morning|Nurse XY|Newborn|NSSK, 02-2026|Dr CD|-|AB",["NSSK"])
x(8,4,"special_care_provisions_checklist","Child-Friendly and Safe Area Check","COP.8.d",
  "Provisions for children are in place.",
  "Date|Area|Weighing scale and weight on chart|Child sizes of equipment|Bed rails and hazards|Carer can stay|Gap and action|Checked by",
  "01-08-2026|Children's ward|Yes|Yes|One rail loose|Yes|Repaired 01-08-2026|XY",["WHOCHILD"])
x(8,5,"paediatric_assessment_record","Child Nutrition, Growth, Development and Immunisation","COP.8.e",
  "The four parts of each child's assessment.",
  "Date|Patient ID and age|Weight and height|Growth chart reading|Feeding|Milestones for age|Vaccines due or missed|Action|Recorded by",
  "05-08-2026|SH-000205, 1 y|8.0 kg, 73 cm|Low weight for age|Poor|Yes|MR dose due|Diet advice, vaccine given|Dr CD",["IMM","MCP"])
x(8,6,"abduction_prevention_abuse_response_log","Child Protection Incident and Drill Log","COP.8.f",
  "Drills, security checks, missing child events and abuse reports. Keep confidential; do not write the child's name.",
  "Date and time|Patient ID or drill|Type of event|Action taken|Police or authority informed (time, to whom)|Follow-up|Recorded by",
  "06-08-2026, 11:00|Drill|Missing baby drill|Exits closed in 3 min|-|Add staff at back door|AB",["POCSO","PINKI","NCMEC"])

x(9,1,"sedation_guidance_location_depth_register","Sedation Places and Depth Register","COP.9.a",
  "Where sedation is allowed, how deep, and by whom.",
  "Location|Procedures|Depth allowed|Medicines used|Who may give|Procedure version|Approved by and date",
  "Endoscopy room|Endoscopy|Moderate|As approved list|Dr EF|Version 1|AB, 01-04-2026",["ASA"])
x(9,2,"room_readiness_checklist","Sedation Room Readiness Check","COP.9.a, COP.9.c, COP.9.d",
  "Checked before each sedation list.",
  "Date|Room|Oxygen, suction, bag and mask|Monitors and capnograph|Defibrillator|Resuscitation and reversal medicines|Gap and action|Checked by",
  "07-08-2026|Endoscopy|Yes|Yes|Yes|Yes|-|XY",["ASA"])
x(9,3,"sedation_informed_consent_log","Sedation Consent Register","COP.9.b",
  "Consent was signed before the first sedative.",
  "Date|Patient ID|Procedure|Consent signed (time)|Signed by (relation)|First sedative (time)|Doctor",
  "07-08-2026|SH-000210|Endoscopy|09:10|Self|09:30|Dr EF",[])
x(9,4,"sedation_competence_assignment_log","Sedation Staff Competence and Duty Log","COP.9.c",
  "A trained person gave sedation and a different trained person monitored.",
  "Date|Patient ID|Gave sedation|Monitored|Did the procedure|Training and life support valid|Assigned by",
  "07-08-2026|SH-000210|Dr EF|Nurse XY|Dr GH|Yes|AB",["ASA"])
x(9,5,"intra_procedure_monitoring_record","Sedation Monitoring Chart","COP.9.d",
  "One row about every 5 minutes. Write the patient ID, medicines, doses and times on the sheet.",
  "Time|Heart rate|Cardiac rhythm|Breathing rate|Blood pressure|SpO2|CO2 reading|Level of sedation|Medicine and dose|By",
  "09:35|78|Sinus|16|118/76|98%|36|Moderate|As prescribed|XY",["ASA"])
x(9,6,"recovery_discharge_record","Sedation Recovery and Discharge Record","COP.9.e",
  "Modified Aldrete score: five signs, 0 to 2 each. Discharge at 9 or 10, compared with the patient's baseline.",
  "Time|Patient ID|Movement|Breathing|Blood pressure|Consciousness|SpO2|Total|Discharged by and to",
  "10:30|SH-000210|2|2|2|2|2|10|Dr EF, home with son",["ALDRETE","ASA"])
