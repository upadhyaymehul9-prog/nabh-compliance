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
  "One row per set of observations. Use the partograph also, in active labour. Score on the early warning chart named on the Fill once page.",
  "Date and time|Stage|Breathing rate|SpO2|Temp|BP|Heart rate|Response|Bleeding and womb|Chart result|Action|By",
  "03-08-2026, 14:00|After birth|18|98|36.8|116/76|84|Alert|Normal, firm|No trigger|-|XY",["MEOWS","SBA"])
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
  "Recovery score at discharge. Take the author's permission before using the modified Aldrete score.",
  "Time|Patient ID|Recovery score used and total|Pass mark met (Yes / No)|Back to usual consciousness|Discharged by and to",
  "10:30|SH-000210|Aldrete, as scored|Yes|Yes|Dr EF, home with son",["ALDRETE","ASA"])

# ---- COP.10 to COP.13 ----
x(10,1,"anaesthesia_guidance_location_role_register","Anaesthesia Places and Persons Register","COP.10.a",
  "Where anaesthesia is given, by whom, and the procedure in use.",
  "Location|Types of anaesthesia|Anaesthetist|Registration checked (date)|Procedure version|Confirmed by",
  "Theatre 1|General, spinal|Dr EF|01-04-2026|Version 1|AB",[])
x(10,2,"pre_anaesthesia_assessment_plan_record","Pre-Anaesthesia Assessment and Plan","COP.10.b",
  "One row per patient: findings and the written plan. If an emergency, note what was not done and why.",
  "Date and time|Patient ID|History, allergy, medicines|Airway, heart, lungs|Tests|Plan: type, airway, monitoring, back-up|Fasting advice|Anaesthetist",
  "06-08-2026, 17:00|SH-000220|Diabetes; no allergy|Airway normal, chest clear|Hb, sugar, ECG|Spinal; back-up general|Light meal up to 02:00|Dr EF",["PREANAES","ISAFAST"])
x(10,3,"pre_induction_assessment_record","Pre-Induction Check","COP.10.c",
  "Assessment and checks done immediately before anaesthesia.",
  "Date and time|Patient ID|Identity, consent, site mark|Machine, drugs, oximeter checked|Last food and drink|Pulse, BP, SpO2|Change in plan|Anaesthetist",
  "07-08-2026, 08:20|SH-000220|Yes|Yes|02:00 light meal, 06:00 water|78, 128/80, 99%|None|Dr EF",["WHOSSC"])
x(10,4,"anaesthesia_informed_consent_log","Anaesthesia Consent Register","COP.10.d",
  "Consent was signed before anaesthesia.",
  "Date|Patient ID|Type explained|Signed by (relation)|Language|Consent time|Induction time|Doctor",
  "07-08-2026|SH-000220|Spinal, may need general|Self|Gujarati|07:50|08:30|Dr EF",["KOHLI"])
x(10,5,"intra_anaesthesia_monitoring_record","Anaesthesia Monitoring Chart","COP.10.e",
  "One row at least every 5 minutes. Write patient ID, date and anaesthetist on the sheet.",
  "Time|Heart rate and rhythm|Blood pressure|SpO2|EtCO2|Temperature|Medicine and dose|Fluids and blood loss|Event|By",
  "08:35|76, sinus|118/74|99%|36|36.6|As prescribed|NS 200 ml; 50 ml|-|Dr EF",["AAMON"])
x(10,6,"post_anaesthesia_recovery_discharge_record","Recovery and Discharge from Recovery","COP.10.f",
  "Modified Aldrete score and checks before leaving recovery. Take the author's permission before using the score.",
  "Time|Patient ID|Aldrete total|Pulse, BP, SpO2|Pain score|Vomiting, bleeding|Discharged to|Anaesthetist",
  "10:45|SH-000220|10|80, 122/78, 98%|2|None, none|Ward|Dr EF",["ALDRETE","AAMON"])
x(10,7,"anaesthesia_type_medicines_record","Type of Anaesthesia and Medicines","COP.10.g",
  "Filed in the patient record.",
  "Date|Patient ID|Planned type|Type given|Reason for change|Medicines, doses, times|Anaesthetist",
  "07-08-2026|SH-000220|Spinal|Spinal|-|As prescribed, 08:30|Dr EF",[])
x(10,8,"intraoperative_adverse_event_register","Anaesthesia Adverse Event Register","COP.10.h",
  "Every adverse event, its management and review.",
  "Date|Patient ID|Event|Immediate care|Outcome|Family informed|Reviewed (date)|Action, owner, due date",
  "07-08-2026|SH-000221|Severe low BP after spinal|Fluids, medicine|Recovered|Yes|05-09-2026|Preload protocol, EF, 15-09-2026",[])

x(11,1,"procedural_guidance_in_use_register","Theatre and Procedure Room Register","COP.11.a",
  "Where procedures are done and the written guidance in use.",
  "Room|Procedures allowed|Persons authorised|Guidance version|Confirmed by and date",
  "Theatre 1|General surgery|Dr GH|Version 1|AB, 01-04-2026",[])
x(11,2,"preoperative_assessment_diagnosis_instructions_record","Pre-Operative Assessment and Instructions","COP.11.b",
  "Assessment, diagnosis and instructions before surgery.",
  "Date|Patient ID|Findings|Diagnosis|Planned operation and side|Instructions given|Surgeon",
  "06-08-2026|SH-000220|Right groin swelling|Right inguinal hernia|Hernia repair, right|Fasting, shave not needed, BP tablet|Dr GH",[])
x(11,3,"procedural_informed_consent_log","Procedure Consent Register","COP.11.c",
  "Consent by the doctor, for the named procedure, before it is done.",
  "Date and time|Patient ID|Procedure and side|Signed by (relation)|Doctor who explained|Emergency without consent (reason)",
  "06-08-2026, 18:00|SH-000220|Hernia repair, right|Self|Dr GH|-",["KOHLI"])
x(11,4,"surgical_safety_checklist_wrong_site_prevention_log","Surgical Safety Checklist Record","COP.11.d",
  "Shows the checklist was done. Keep each patient's completed checklist in the patient file.",
  "Date|Patient ID|Site marked|Checklist done in full (Yes / No)|Counts correct|Mismatch or near miss|Coordinator",
  "07-08-2026|SH-000220|Right|Yes|Yes|None|Nurse XY",["WHOSSC"])
x(11,5,"theatre_standard_precautions_briefing_log","Theatre Standard Precautions Check","COP.11.e",
  "Spot checks of precautions.",
  "Date|Theatre|Hand antisepsis|Gown, gloves, mask, eye cover|Sterile field|Sharps and waste|Gap and action|Checked by",
  "07-08-2026|1|Yes|Eye cover missing|Yes|Yes|Reminded staff|XY",["NCDC"])
x(11,6,"operation_note_postoperative_plan_record","Operation Note and After-Care Plan","COP.11.f",
  "One sheet per patient may be used; one row shows the headings.",
  "Date|Patient ID|Procedure and side|Team|Findings, implants, specimens|Blood loss, counts, complications|After-care plan|Surgeon and time",
  "07-08-2026|SH-000220|Hernia repair, right|GH, EF, XY|Indirect hernia; mesh|30 ml, correct, none|Observe 4-hourly, diet at 6 h|Dr GH, 09:45",[])
x(11,7,"theatre_facilities_equipment_supplies_checklist","Theatre Readiness Checklist","COP.11.g",
  "Checked before the day's list.",
  "Date|Theatre|Lights, table, suction, diathermy|Anaesthesia machine and monitors|Sterile sets and indicators|Implants and supplies|Gap and action|Checked by",
  "07-08-2026|1|OK|OK|OK|Mesh available|-|XY",[])
x(11,8,"theatre_quality_assurance_programme_log","Theatre Quality Indicator Review","COP.11.h",
  "Monthly review of theatre safety.",
  "Month|Cases|Checklist in real time (%)|Consent before procedure (%)|Cancellations and reasons|Wrong-site events and near misses|Site infections, returns|Action, owner, date",
  "July 2026|60|95|100|2, fever|0, 1 near miss|1, 0|Mark audit, XY, 15-08-2026",["WHOSSC","NCDC"])
x(11,9,"organ_transplant_programme_status_compliance_record","Organ Transplant Status Review","COP.11.i",
  "Yearly statement of whether we do transplant work, and the legal position.",
  "Review date|Transplant or retrieval done here (Yes / No)|Registration No. and validity|Transplant coordinator|If none, where we refer|Confirmed by",
  "01-04-2026|No|-|-|Example Medical College|AB",["THOA","THOR"])
x(11,10,"organ_donation_awareness_record","Organ and Eye Donation Awareness Record","COP.11.j",
  "Awareness activities and requests made to families.",
  "Date|Activity or request|Audience or patient ID|By|Result or referral",
  "13-08-2026|Staff session on donation|18 staff|AB|2 pledges",["THOA","THOR"])

x(12,1,"vulnerable_patient_identification_register","Vulnerable Patient Register","COP.12.a",
  "Patients identified as vulnerable and the extra care given.",
  "Date|Patient ID|Why vulnerable|Where identified|Extra care|By",
  "08-08-2026|SH-000230|Age 82, confused|Emergency|Bed near nurses, family stays|XY",[])
x(12,2,"care_environment_measures_log","Safe Surroundings Check","COP.12.b",
  "Safety of the surroundings of vulnerable patients.",
  "Date and shift|Patient ID|Bed low, locked, rails|Call bell and water in reach|Identity band|Carer present|Missing patient or other event|Checked by",
  "08-08-2026, Night|SH-000230|Yes|Yes|Yes|Yes|None|XY",["MORSE","RPWD"])
x(12,3,"falls_risk_identification_management_record","Falls Risk Assessment (Morse)","COP.12.c",
  "Morse Fall Scale result and action. Take the authors' permission before using the scale.",
  "Date|Patient ID|Total score|Risk level|Measures|Fall (time, harm)|By",
  "08-08-2026|SH-000230|As scored|High|Low bed, help to toilet|None|XY",["MORSE"])
x(12,4,"pressure_ulcer_risk_identification_management_record","Pressure Ulcer Risk Record (Braden)","COP.12.d",
  "Braden Scale result. Take the authors' permission before using the scale.",
  "Date and time|Patient ID|Braden total|Skin findings|Position changed to|Other measures|New sore (Yes / No)|By",
  "08-08-2026, 10:00|SH-000230|14|Skin intact|Left side|Air mattress|No|XY",["AHRQPU","BRADEN"])
x(12,5,"dvt_vte_risk_identification_management_record","Clot (VTE) Risk Record","COP.12.e",
  "Padua for medical, Caprini for surgical patients. Take the authors' permission before using these scores.",
  "Date|Patient ID|Score used and total|Bleeding risk|Mechanical method|Medicine ordered (Yes / No)|Leg or chest signs|Doctor",
  "08-08-2026|SH-000230|Padua, as scored|Low|Stockings|Yes|None|Dr AB",["PADUA","CAPRINI","VTE"])
x(12,6,"restraint_order_episode_record","Restraint Order and Monitoring","COP.12.f",
  "One sheet for each episode. Observe every 15 minutes; write further rows overleaf.",
  "Patient ID|Mental illness (Yes / No)|Reason and other ways tried|Type, start, end time|Authorised by|Family or representative told (time)|Observations|Stopped (time), injury",
  "SH-000231|No|Pulling tube; talk, family tried|Wrist, 22:00 to 23:00|Dr AB|Son, 22:10|Circulation good|22:45, none",["MHCA","RAVEESH"])

x(13,1,"pain_assessment_record","Pain Assessment Record","COP.13.a",
  "Scale used, score and plan.",
  "Date and time|Patient ID|Scale and score|Site and type|Effect on sleep and movement|Plan|By",
  "09-08-2026, 09:00|SH-000240|NRS 7|Right knee, aching|Cannot walk|Medicine, ice, rest|XY",["ISSP","FLACC"])
x(13,2,"pain_titration_record","Pain Treatment and Response","COP.13.b",
  "Response to each measure and what was changed.",
  "Time given|Patient ID|Medicine or measure|Score before|Recheck time|Score after|Side effects|Change and by whom",
  "09:15|SH-000240|As prescribed|7|10:15|3|None|Continue, Dr AB",["PAINRX"])
x(13,3,"rehabilitation_scope_alignment_record","Rehabilitation Scope Review","COP.13.c",
  "What we offer and where we refer.",
  "Review date|Services offered|Patient groups|Hours|Referral place for others|Barrier-free access checked|Confirmed by",
  "01-04-2026|Physiotherapy|Adults, orthopaedic|9 to 5|Example Rehab Centre|Yes|AB",["RPWD","WHOREHAB"])
x(13,4,"collaborative_rehabilitation_plan_record","Rehabilitation Plan","COP.13.d",
  "Joint goals and review.",
  "Date|Patient ID|Goal|Therapy and how often|Who planned (including patient, family)|Review date|Progress",
  "09-08-2026|SH-000240|Walk 20 metres|Exercises twice daily|Dr, physiotherapist, nurse, patient, daughter|12-08-2026|Walking with frame",["WHOREHAB"])
x(13,5,"nutritional_risk_screening_assessment_record","Nutrition Screening Record (NRS-2002)","COP.13.e",
  "NRS-2002 result and plan. Take the authors' permission before using the tool.",
  "Screen date|Patient ID|NRS-2002 total|At risk (Yes / No)|If at risk, assessment and plan|By",
  "09-08-2026|SH-000241|As scored|Yes|Dietitian review, high protein|XY",["NRS","KONDRUP"])
x(13,6,"therapeutic_diet_plan_provision_record","Therapeutic Diet Record","COP.13.f",
  "Diet ordered, sent to the kitchen and received.",
  "Date|Patient ID|Diet ordered by|Diet type|Slip sent to kitchen (time)|Reached patient (nurse)|Eaten or refused|Action",
  "09-08-2026|SH-000241|Dr AB|Diabetic, soft|08:00|XY|Half eaten|Dietitian informed",["KITCHEN"])
