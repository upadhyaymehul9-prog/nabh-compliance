# -*- coding: utf-8 -*-
"""All 35 AAC records. (file, standard, number, title, codes, shows, columns, example, refs)."""
R = []
def r(name, s, n, title, codes, shows, cols, example, refs):
    R.append((name, s, n, title, codes, shows, cols, example, refs))

# AAC.1
r("AAC.1_Record_01_scope_of_services_register", 1, 1, "Scope of Service Register", "AAC.1.a to AAC.1.c",
  ["Each department has a written and approved scope.", "The scope is reviewed when things change."],
  ["Department", "Services provided", "Limits (not done here)", "Hours and cover", "Approved by and date", "Next review"],
  ["Out-patient (example)", "General medical consultation", "No admission from this clinic", "09:00 to 17:00; duty doctor after hours", "AB, 05-01-2026", "05-01-2027"],
  ["H2"])
r("AAC.1_Record_02_out_of_scope_presentation_log", 1, 2, "Out-of-Scope Patient Log", "AAC.1.c, AAC.2.c",
  ["What happened to a patient whose need we could not meet.", "The patient was guided or referred."],
  ["Date and time", "Patient name or ID", "Need", "Emergency care given (Yes / No)", "Referred to", "Entry by"],
  ["09-03-2026, 16:40", "Example Patient B", "Dialysis", "No", "Example District Hospital", "XY"],
  ["CEA", "H2"])
# AAC.2
r("AAC.2_Record_01_registration_admission_log", 2, 1, "Registration and Admission Log", "AAC.2.a, AAC.2.b",
  ["Patients are registered and admitted by a set method.", "Each patient gets a unique identification number.",
   "Identity is checked with at least two details, never the room number.", "General consent is taken at admission."],
  ["Date and time", "Unique ID No.", "Patient name", "Age / Sex", "Two details checked", "Visit type", "Admitted (Yes / No)", "General consent (Yes / No)", "Ward / bed", "Entry by"],
  ["14-02-2026, 10:05", "SH-000142", "Example Patient A", "52 y / F", "Name and date of birth", "In-patient", "Yes", "Yes", "General ward / 4", "XY"],
  ["H1", "H2", "WHOID"])
r("AAC.2_Record_02_unidentified_patient_registration_log", 2, 2, "Unidentified Patient Log", "AAC.2.a, AAC.2.b",
  ["A temporary identifier is used when identity is not known.", "The confirmed identity replaces it later."],
  ["Date and time", "Temporary identifier", "Brought by", "Identity confirmed on", "Name confirmed", "Temporary record closed by"],
  ["02-03-2026, 22:15", "UNKNOWN-M-001", "Ambulance (example)", "03-03-2026", "Example Patient C", "XY"],
  ["EHR", "WHOID"])
r("AAC.2_Record_03_duplicate_number_audit_log", 2, 3, "Duplicate ID Number Check", "AAC.2.b",
  ["The list of ID numbers is checked for two numbers given to one person, or one number to two persons.",
   "Wrong entries are merged or separated."],
  ["Date of check", "How checked", "Duplicates found", "ID numbers affected", "Action taken", "Checked by"],
  ["31-03-2026", "Matched name, date of birth and phone", "1", "SH-000088, SH-000131", "Merged after confirming with patient", "XY"],
  ["EHR"])
r("AAC.2_Record_04_non_accepted_presentation_log", 2, 4, "Patients Not Accepted Log", "AAC.2.c",
  ["Patients are accepted only when we can provide the service.", "Others are guided to a suitable hospital."],
  ["Date and time", "Patient name or ID", "Service needed", "Why not accepted", "Care given first", "Guided or referred to", "Entry by"],
  ["11-04-2026, 11:20", "Example Patient D", "Neurosurgery", "Service not provided", "Assessed and stabilised", "Example Medical College Hospital", "XY"],
  ["CEA", "H2"])
r("AAC.2_Record_05_bed_non_availability_log", 2, 5, "No Bed Available Log", "AAC.2.d",
  ["What was done when no bed was free."],
  ["Date and time", "Patient name or ID", "Emergency care given (Yes / No)", "Receiving hospital spoken to", "Time sent", "Notes and transport sent (Yes / No)", "Entry by"],
  ["20-05-2026, 19:05", "Example Patient E", "Yes", "Example City Hospital, Dr CD", "19:40", "Yes", "XY"],
  ["H1", "H2", "KUL"])
r("AAC.2_Record_06_clinical_prioritization_log", 2, 6, "Triage and Priority Log", "AAC.2.e",
  ["Patients are seen in order of medical need.", "Colour: Red (see at once), Yellow (see soon), Green (can wait)."],
  ["Date and time", "Patient name or ID", "Age", "Triage colour", "Sign that decided it", "Time seen by doctor", "Triage by"],
  ["01-06-2026, 08:12", "Example Patient F", "61 y", "Red", "Oxygen saturation below 92%", "08:12", "Nurse XY"],
  ["IITT"])
r("AAC.2_Record_07_transfer_referral_log", 2, 7, "Transfer and Referral Log", "AAC.2.f",
  ["Transfers in and out are planned, explained and handed over."],
  ["Date and time", "Patient name or ID", "In or out", "Other hospital and doctor", "Reason", "Escort and transport", "Notes sent or received (Yes / No)", "Entry by"],
  ["15-06-2026, 14:30", "Example Patient G", "Out", "Example Cardiac Centre, Dr EF", "Needs cath lab", "Nurse and ALS ambulance", "Yes", "XY"],
  ["H2", "KUL"])
# AAC.3
r("AAC.3_Record_01_initial_assessment_audit_log", 3, 1, "First Assessment Check", "AAC.3.a, AAC.3.b",
  ["A sample of records is checked for a complete first assessment and care plan.", "The time taken is compared with our time limit."],
  ["Date of check", "Patient ID", "Patient type", "Assessment complete (Yes / No)", "Time taken", "Within our limit (Yes / No)", "Care plan written (Yes / No)", "Checked by"],
  ["30-06-2026", "SH-000142", "In-patient", "Yes", "50 minutes", "Yes", "Yes", "XY"],
  ["H2"])
r("AAC.3_Record_02_assessment_gap_refusal_capa", 3, 2, "Assessment Gaps, Refusals and Actions", "AAC.3.a, AAC.3.c",
  ["Missing or late assessments and refusals are recorded and acted on."],
  ["Date", "Patient ID", "Gap or refusal", "Explanation given or cause", "Action taken", "Closed by and date"],
  ["02-07-2026", "SH-000207", "Allergy history not written", "Form section was missed", "Doctor completed it; form revised", "AB, 09-07-2026"],
  ["H2"])
# AAC.4
r("AAC.4_Record_01_specimen_handling_log", 4, 1, "Sample Receipt and Disposal Log", "AAC.4.c",
  ["Each sample is tracked from collection to disposal."],
  ["Sample number", "Patient ID", "Test", "Collected (date, time, by)", "Received in laboratory", "Kept until", "Disposed (date, route, by)"],
  ["L-0451", "SH-000142", "Blood sugar", "01-07-2026, 07:30, XY", "07:50", "02-07-2026", "03-07-2026, waste agency, PQ"],
  ["GCLP"])
r("AAC.4_Record_02_specimen_rejection_log", 4, 2, "Sample Rejection Log", "AAC.4.c",
  ["Unfit samples are rejected with a reason and collected again."],
  ["Date and time", "Sample number", "Patient ID", "Reason rejected", "Who was told", "New sample received", "Entry by"],
  ["01-07-2026, 08:05", "L-0452", "SH-000150", "Haemolysed", "Ward nurse AB", "08:45", "XY"],
  ["GCLP"])
r("AAC.4_Record_03_lab_tat_tracking", 4, 3, "Laboratory Turnaround Time Log", "AAC.4.d",
  ["Reports are compared with the time fixed for each test."],
  ["Date", "Sample number", "Test", "Routine or urgent", "Received", "Reported", "Our time limit", "Met (Yes / No)"],
  ["01-07-2026", "L-0451", "Blood sugar", "Routine", "07:50", "09:10", "4 hours", "Yes"],
  ["GCLP"])
r("AAC.4_Record_04_critical_result_notification_log", 4, 4, "Critical Laboratory Result Log", "AAC.4.e",
  ["Critical results are told to a doctor by telephone and read back."],
  ["Date and time", "Patient ID", "Test and value", "Told to", "Told by", "Time told", "Read back (Yes / No)"],
  ["01-07-2026, 09:00", "SH-000142", "Potassium 6.8 mmol/L", "Dr AB", "Technician XY", "09:04", "Yes"],
  ["GCLP", "WHOHO"])
r("AAC.4_Record_05_outsourced_lab_register", 4, 5, "Outside Laboratory Register", "AAC.4.f",
  ["Outside laboratories are chosen on their quality system and reviewed."],
  ["Laboratory", "Tests sent", "Registration or accreditation seen", "Quality results seen", "Approved by and date", "Next review", "Problems noted"],
  ["Example Reference Lab", "Hormone tests", "Certificate on file", "External quality report 2026", "AB, 10-01-2026", "10-01-2027", "None"],
  ["LQSI"])
r("AAC.4_Record_06_lab_qa_programme_log", 4, 6, "Laboratory Quality Control Log", "AAC.4.g",
  ["Internal quality control and external assessment results, and the action taken."],
  ["Date", "Test or analyser", "Internal or external", "Control level or sample", "Result", "Accepted (Yes / No)", "Action", "By"],
  ["01-07-2026", "Glucose", "Internal", "Level 1", "Within limits", "Yes", "None", "XY"],
  ["GCLP"])
r("AAC.4_Record_07_equipment_calibration_downtime_log", 4, 7, "Laboratory Equipment Log", "AAC.4.h",
  ["Calibration, maintenance and breakdowns, and what was done while equipment was out of use."],
  ["Equipment and ID", "Work (calibration, service, repair)", "Date", "Done by", "Result", "Out of use from and to", "Back-up used", "Cleared by"],
  ["Analyser A1", "Calibration", "05-07-2026", "Service engineer", "Passed", "Not needed", "Not needed", "AB"],
  ["GCLP"])
# AAC.5
r("AAC.5_Record_01_pre_imaging_safety_screening_log", 5, 1, "Screening Before Imaging Log", "AAC.6.c",
  ["Risks are checked before imaging."],
  ["Date", "Patient ID", "Examination", "Pregnancy possible", "Contrast reaction, asthma, kidney disease", "Metal or implant (MRI)", "Decision", "By"],
  ["06-07-2026", "SH-000188", "Abdomen X-ray", "No", "Not applicable", "Not applicable", "Proceed", "XY"],
  ["ACRCM", "ACRMR", "AERB16"])
r("AAC.5_Record_02_imaging_tat_tracking", 5, 2, "Imaging Turnaround Time Log", "AAC.5.d",
  ["Reports are compared with the time fixed for each examination."],
  ["Date", "Patient ID", "Examination", "Done at", "Reported at", "Our time limit", "Met (Yes / No)", "By"],
  ["06-07-2026", "SH-000188", "Chest X-ray", "10:00", "11:15", "4 hours", "Yes", "XY"],
  ["ACRCOM"])
r("AAC.5_Record_03_critical_imaging_notification_log", 5, 3, "Critical Imaging Finding Log", "AAC.5.e",
  ["Urgent findings are told at once and directly."],
  ["Date and time", "Patient ID", "Examination and finding", "Told to", "Told by", "Time told", "Phone or in person"],
  ["06-07-2026, 10:20", "SH-000190", "Chest X-ray: pneumothorax", "Dr AB", "Dr CD", "10:22", "Phone"],
  ["ACRCOM"])
r("AAC.5_Record_04_outsourced_imaging_register", 5, 4, "Outside Imaging Centre Register", "AAC.5.f",
  ["Outside centres are chosen on quality and legal permissions, and reviewed."],
  ["Centre", "Examinations sent", "AERB licence or PC-PNDT registration seen", "Quality checks seen", "Approved by and date", "Next review", "Problems noted"],
  ["Example Scan Centre", "CT scan", "AERB licence on file", "Quality test report 2026", "AB, 10-01-2026", "10-01-2027", "None"],
  ["AERB16", "PNDT"])
r("AAC.5_Record_05_imaging_qa_programme_log", 5, 5, "Imaging Quality and Peer Review Log", "AAC.5.g, AAC.5.h",
  ["Quality checks and sample review of protocols, images and reports."],
  ["Date", "Type (equipment test or peer review)", "Machine or sample", "Reviewer or agency", "Finding", "Action", "Closed by and date"],
  ["30-07-2026", "Peer review", "10 chest X-ray reports", "Dr EF", "1 difference in wording", "Discussed; format updated", "AB, 05-08-2026"],
  ["AERB16"])
r("AAC.5_Record_06_imaging_equipment_calibration_radiation_safety_downtime_log", 5, 6, "Imaging Equipment Log", "AAC.5.i, AAC.6.d",
  ["Calibration, service, protective equipment checks and breakdowns."],
  ["Equipment and ID", "Work done", "Date", "Done by", "Result", "Out of use from and to", "Patients sent to", "Cleared by"],
  ["X-ray unit X1", "Quality assurance test", "12-07-2026", "Authorised agency", "Passed", "Not needed", "Not needed", "AB"],
  ["AERB16", "AERB25"])
# AAC.6
r("AAC.6_Record_01_laboratory_safety_incident_log", 6, 1, "Laboratory Safety Incident Log", "AAC.6.a",
  ["Accidents, spills and injuries are recorded and learned from."],
  ["Date and time", "What happened", "Person affected (role)", "Likely cause", "First aid and follow-up", "Action to prevent repeat", "Closed by and date"],
  ["13-07-2026, 11:00", "Small blood spill", "No injury", "Tube not capped", "Cleaned and disinfected", "Reminder on capping", "AB, 13-07-2026"],
  ["GCLP"])
r("AAC.6_Record_02_staff_immunisation_log", 6, 2, "Laboratory Staff Vaccination Log", "AAC.6.b",
  ["Vaccination and training status of laboratory and housekeeping staff. Keep this record confidential."],
  ["Staff name or code", "Role", "Hepatitis B doses (dates)", "Antibody level checked on", "Tetanus (date)", "Safety training date", "Entry by"],
  ["Staff L-02", "Technician", "01-01, 01-02, 01-07-2025", "10-09-2025", "Not applicable", "05-01-2026", "XY"],
  ["GCLP"])
# AAC.7
r("AAC.7_Record_01_responsible_clinician_log", 7, 1, "Responsible Doctor Log", "AAC.7.a",
  ["Who is responsible for the patient at each stage."],
  ["Date and time", "Patient ID", "Ward or area", "Responsible doctor", "Changed to (covering doctor)", "Reason", "Entry by"],
  ["14-07-2026, 17:00", "SH-000142", "General ward", "Dr AB", "Dr CD", "Off duty", "Nurse XY"],
  [])
r("AAC.7_Record_02_referral_information_sharing_log", 7, 2, "Referral and Spoken Order Log", "AAC.7.b",
  ["Referrals are answered, and spoken orders are written, read back and signed."],
  ["Date and time", "Patient ID", "Referral or spoken order", "From", "To", "Details and urgency", "Read back (Yes / No)", "Answered or signed by and time"],
  ["14-07-2026, 11:00", "SH-000142", "Referral", "Dr AB", "Surgery, Dr EF", "Abdominal pain; urgent", "Not applicable", "Dr EF, 12:10"],
  ["WHOHO"])
r("AAC.7_Record_03_shift_handover_register", 7, 3, "Shift Handover Register (SBAR)", "AAC.7.c",
  ["Handover uses SBAR: Situation, Background, Assessment, Recommendation. SBAR was adapted for health care at Kaiser Permanente."],
  ["Date and shift", "Patient ID", "Situation", "Background", "Assessment", "Recommendation", "Given by", "Received by"],
  ["14-07-2026, night", "SH-000142", "Fever, day 2", "Diabetes", "Pulse 96, early warning score 2", "Check sugar 06:00", "Nurse AB", "Nurse CD"],
  ["NHSSBAR", "SBAR", "WHOHO"])
r("AAC.7_Record_04_internal_transfer_log", 7, 4, "Internal Transfer Log", "AAC.7.d",
  ["Patients are moved inside the hospital with checks, escort and handover."],
  ["Date and time", "Patient ID", "From", "To", "Fit to move (Yes / No)", "Escort and equipment", "Received by and time"],
  ["14-07-2026, 15:20", "SH-000142", "Ward", "Imaging", "Yes", "Nurse XY; wheelchair", "Technician PQ, 15:30"],
  ["KUL", "SBAR"])
# AAC.8
r("AAC.8_Record_01_discharge_summary_issuance_lama_log", 8, 1, "Discharge Summary Issue Log", "AAC.8.a",
  ["Everyone leaving gets a summary, including patients leaving against medical advice."],
  ["Date and time", "Patient ID", "Type (discharge, transfer, against advice, death)", "Risks explained (if against advice)", "Summary given to", "Signature", "Given by"],
  ["15-07-2026, 12:00", "SH-000142", "Discharge", "Not applicable", "Patient", "Signed", "Nurse XY"],
  ["H2"])
r("AAC.8_Record_02_discharge_summary_content_audit", 8, 2, "Discharge Summary Content Check", "AAC.8.b, AAC.8.c",
  ["A sample of summaries is checked for all required parts."],
  ["Date of check", "Patient ID", "Doctor and ID details", "Both dates", "Illness and findings", "Tests and treatment", "Condition at leaving", "Checked by"],
  ["31-07-2026", "SH-000142", "Yes", "Yes", "Yes", "Yes", "Yes", "XY"],
  ["H2"])
r("AAC.8_Record_03_followup_urgent_care_instruction_log", 8, 3, "Follow-up and Urgent Care Advice Check", "AAC.8.d, AAC.8.e",
  ["Advice is written clearly, explained and understood."],
  ["Date", "Patient ID", "Medicines explained", "Follow-up date and place", "When to come urgently explained", "Language used", "Patient said it back (Yes / No)", "By"],
  ["15-07-2026", "SH-000142", "Yes", "22-07-2026, OPD", "Yes", "Gujarati", "Yes", "Nurse XY"],
  ["H2"])
r("AAC.8_Record_04_death_summary_register", 8, 4, "Death Summary Register", "AAC.8.f",
  ["The death summary includes the cause of death."],
  ["Date and time of death", "Patient ID", "Certifying doctor", "Cause of death written (Yes / No)", "Medico-legal (Yes / No)", "Summary given to", "Reported to Registrar on"],
  ["18-07-2026, 04:10", "SH-000300", "Dr AB", "Yes", "No", "Son (example)", "19-07-2026"],
  ["MCCD", "H2"])
r("AAC.8_Record_05_planned_discharge_special_needs_log", 8, 5, "Planned Discharge and Special Needs Log", "AAC.8.g",
  ["Discharge is planned early and special needs are arranged."],
  ["Patient ID", "Expected discharge date", "Special needs after discharge", "Who will care at home", "Arranged or taught", "Done by and date"],
  ["SH-000142", "15-07-2026", "Insulin injection at home", "Daughter (example)", "Taught injection technique", "Nurse XY, 14-07-2026"],
  [])
