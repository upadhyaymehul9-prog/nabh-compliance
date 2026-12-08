# -*- coding: utf-8 -*-
"""AAC.1 (services) and AAC.3 (assessment)."""
H = "«Hospital Name»"

P1 = dict(n=1, title="Policy on Our Healthcare Services and Their Display",
  purpose=["To set out which healthcare services " + H + " provides, the limits of each department, and how "
           "patients are told about them.",
           "It applies to all clinical and diagnostic departments, the reception and registration staff, and "
           "the management of the hospital."],
  topics=[
    ("Choosing and defining our services", [
      "The management writes down the healthcare services the hospital provides.",
      "The services are chosen to match what the people of our area need.",
      "A service is not offered or advertised unless it is on this written list."]),
    ("People and facilities behind each service", [
      "Each listed service has the diagnosis and treatment facilities it needs.",
      "Suitably qualified persons run each service and cover out-patients, admitted patients and emergencies.",
      "If the cover for a service is missing for a time, reception and the emergency area are told."]),
    ("Scope of each department", [
      "Each department has a written statement of what it does, what it does not do, its working hours and "
      "how cover is arranged after hours.",
      "The department head prepares it and the management approves it.",
      "It is revised when the department's staff, equipment or work changes."]),
    ("Display and information", [
      "The services are displayed where patients can easily see them, in at least two languages.",
      "The hospital's name board, directions inside the building, registration details, doctors' names and "
      "registration numbers, charges, timings, nearby emergency contact numbers and patients' rights and "
      "responsibilities are displayed.",
      "The notices required by law, including the notice under the PC-PNDT law where it applies, are "
      "displayed.",
      "The display is changed when a service starts or stops."]),
    ("When we do not provide a service", [
      "The patient is told clearly and guided to a suitable hospital.",
      "In an emergency, the treatment needed to stabilise the patient is given first, with the staff and "
      "facilities we have, and then a safe transfer is arranged."]),
  ],
  req=[("AAC.1.a", "Commitment", "A written list of services that fits local need", "2.1"),
       ("AAC.1.b", "Commitment", "Qualified staff and facilities for each service, in all settings", "2.2"),
       ("AAC.1.c", "Commitment*", "A written scope for every department", "2.3"),
       ("AAC.1.d", "Commitment", "Services shown where people can see them", "2.4")],
  refs=["CEA", "H1", "H2", "NABH", "PNDTR"])

S1 = dict(file="SOP_AAC.1.c_scope_of_services.docx", no="«AAC/SOP/01A»", short="SOP: Scope of Services",
  title="Defining and Displaying the Scope of Services", codes="AAC.1.a to AAC.1.d",
  purpose="This procedure explains how " + H + " writes the scope of each department, keeps it up to date, "
          "displays the services, and handles a patient whose need is outside our scope.",
  sections=[
    ("Writing the scope of a department", [
      "The scope is a short written statement of what a department can and cannot do.",
      ("steps", [
        "The department head lists the conditions and procedures the department handles.",
        "The head writes the limits clearly, for example age groups or procedures not done here.",
        "The head writes the working hours and who covers out-patients, admitted patients and emergencies.",
        "The head lists the equipment and trained staff the service depends on.",
        "The management checks the statement against the staff and facilities actually available, then signs "
        "and dates it.",
        "The head enters it in the scope of service register (AAC.1 Record 01)."])]),
    ("Keeping it up to date", [
      ("steps", [
        "Review the statement when a doctor or key staff member joins or leaves, equipment is added or is out "
        "of use for a long time, or a service starts or stops.",
        "Review it also on the review date written on the document.",
        "Give the new version to reception, the emergency area and the department, and remove the old one."])]),
    ("Display", [
      ("steps", [
        "Display the list of services at the entrance and reception, in at least two languages.",
        "Display the name board, directions, hospital registration details, doctors' names with registration "
        "numbers, charges, timings, nearby emergency contact numbers and patients' rights and "
        "responsibilities.",
        "Display the PC-PNDT notice in English and the local language wherever ultrasound or other covered "
        "techniques are used.",
        "Walk through the hospital on each review date and correct any notice that is missing, old or hard to "
        "read."])]),
    ("A patient whose need is outside our scope", [
      ("steps", [
        "Reception or the nurse informs the duty doctor.",
        "The doctor first checks whether the patient has an emergency. If so, give the treatment needed to "
        "stabilise the patient before anything else.",
        "Explain to the patient or family that the service is not available here.",
        "Refer the patient to a suitable hospital with the clinical notes and safe transport, as in the "
        "transfer SOP (AAC.2).",
        "Enter the case in the out-of-scope log (AAC.1 Record 02)."])]),
  ],
  refs=["CEA", "H1", "H2", "PNDTR"],
  map=[("2 Writing the scope", "NABH (2022) AAC.1; MoHFW (n.d.-a, n.d.-b)"),
       ("3 Keeping it up to date", "NABH (2022) AAC.1"),
       ("4 Display", "MoHFW (n.d.-a, n.d.-b); PC-PNDT Rules, 1996"),
       ("5 Outside our scope", "Clinical Establishments Act § 12(2); MoHFW (n.d.-a, n.d.-b)")],
  fill=["Person who keeps the scope register", "Who approves a scope statement",
        "Languages used on notices", "Places where services are displayed",
        "Nearby hospitals for referral, with phone numbers"])

P3 = dict(n=3, title="Policy on Assessment and Reassessment of Patients",
  purpose=["To set out how " + H + " assesses patients, plans their care, reassesses them and acts early when "
           "a patient becomes worse.",
           "It applies to out-patients, day-care patients, admitted patients and emergency patients."],
  topics=[
    ("First assessment", [
      "Every patient has a first assessment by a qualified or trained person.",
      "A registered doctor decides, from the findings, on out-patient treatment, tests, admission, or transfer "
      "or referral.",
      "The first assessment is written in the patient's record with date, time, name and signature.",
      "The hospital fixes the time limit within which it must be completed for each type of patient.",
      "Emergency patients are sorted by urgency (triage) and the sickest are seen first."]),
    ("Care plan", [
      "The first assessment leads to a written plan of care.",
      "The plan states the main problems, the tests and treatment planned, and what we aim to achieve.",
      "The plan is explained to the patient or family in a language they understand."]),
    ("Reassessment", [
      "Admitted patients are reassessed at least once a day, and more often when their condition needs it.",
      "Each reassessment is written down, with the response to treatment and the next step, including "
      "discharge planning."]),
    ("Follow-up of out-patients", [
      "Where follow-up is needed, the out-patient is told when and where to come back, and this is written on "
      "the prescription or record."]),
    ("Early warning of deterioration", [
      "Nurses record vital signs of admitted patients and use an early warning score to find patients who are "
      "becoming worse.",
      "For adults aged 16 years and over we use the National Early Warning Score 2 (NEWS2).",
      "NEWS2 is not used for children under 16 or for pregnant women. The doctor decides how they are watched.",
      "A raised score leads to a set response, including a call to a doctor. A staff member who is worried "
      "calls a doctor even if the score is low."]),
    ("Refusal", [
      "A patient may refuse all or part of the assessment. The risk is explained and the refusal is written "
      "down."]),
  ],
  req=[("AAC.3.a", "CORE*", "First assessment for every type of patient", "2.1"),
       ("AAC.3.b", "Achievement", "A written care plan comes out of it", "2.2"),
       ("AAC.3.c", "CORE", "Repeat checks to judge progress and plan the next step", "2.3"),
       ("AAC.3.d", "Commitment", "Out-patients know when to return", "2.4"),
       ("AAC.3.e", "Commitment", "Signs of worsening are picked up early and acted on", "2.5")],
  refs=["H1", "H2", "IITT", "NABH", "NEWS2"])

S3 = dict(file="SOP_AAC.3.a_initial_assessment.docx", no="«AAC/SOP/03A»", short="SOP: Assessment of Patients",
  title="Assessment, Reassessment and Early Warning", codes="AAC.3.a to AAC.3.e",
  purpose="This procedure explains how a patient is assessed on arrival, how the plan of care is written, how "
          "the patient is checked again, and how a worsening patient is picked up early.",
  sections=[
    ("First assessment", [
      "For an emergency patient, triage and life-saving care come first. The triage method is described in the "
      "AAC.2 SOP on bed availability and priority.",
      ("steps", [
        "Check the patient's identity with two details.",
        "Record the main complaint and how long it has been present.",
        "Record the history that matters: past illness, current medicines and allergies.",
        "Record the vital signs.",
        "Examine the patient and record the findings.",
        "Write the working diagnosis.",
        "A registered doctor decides the next step: out-patient treatment, tests, admission, or transfer or "
        "referral.",
        "Write the date and time, and sign with your name."]),
      "A sample of records is checked for completeness and time taken (AAC.3 Record 01). Gaps are recorded and "
      "acted on (AAC.3 Record 02)."]),
    ("The care plan", [
      ("steps", [
        "List the patient's main problems.",
        "Write the tests, treatment and nursing care planned for each.",
        "Write what you aim to achieve and, where possible, the expected day of discharge.",
        "Explain the plan to the patient or family and record that you did."])]),
    ("Reassessment", [
      ("steps", [
        "See every admitted patient at least once a day, and more often when needed.",
        "Record how the patient has responded to treatment.",
        "Change the plan when needed and write the reason.",
        "Plan the discharge early, and record special needs for care at home."]),
      "For an out-patient who needs follow-up, write the date or period of the next visit on the prescription "
      "and tell the patient."]),
    ("Early warning score (NEWS2)", [
      "NEWS2 was published by the Royal College of Physicians. Seven things are used: breathing rate, oxygen "
      "saturation, whether the patient is on oxygen, systolic blood pressure, pulse, level of consciousness "
      "(including new confusion) and temperature. Each gets points, and the points are added. Use the official "
      "NEWS2 chart, printed in colour and not changed, kept at the nurses' station.",
      "Do not use NEWS2 for children under 16 or for pregnant women. Use it with caution for a patient with a "
      "spinal cord injury.",
      ("table", [["Total score", "Watch the patient", "Response"],
                 ["0", "At least every 12 hours", "Continue routine monitoring"],
                 ["1 to 4", "Every 4 to 6 hours", "A registered nurse assesses and decides if more is needed"],
                 ["3 in any one measure", "At least every hour", "Urgent review by a doctor"],
                 ["5 to 6", "At least every hour", "Urgent review by a doctor skilled in acute illness"],
                 ["7 or more", "Continuously", "Emergency review by a team with critical care skills; move to a "
                  "higher level of care"]], [38, 42, 85]),
      "If " + H + " does not have a critical care team or unit, the doctor on duty gives immediate care and "
      "arranges transfer."]),
    ("When a patient refuses assessment", [
      ("steps", [
        "Find out why, and explain what could happen without the assessment.",
        "Record what was refused, what you explained, the date and time, and take a signature where possible.",
        "Tell the senior doctor if the refusal puts the patient in danger.",
        "Enter the refusal in AAC.3 Record 02."])]),
  ],
  refs=["H1", "H2", "IITT", "NEWS2", "WHOID"],
  map=[("2 First assessment", "MoHFW (n.d.-a, n.d.-b); WHO Collaborating Centre (2007); WHO (n.d.)"),
       ("3 Care plan", "NABH (2022) AAC.3"),
       ("4 Reassessment", "MoHFW (n.d.-a, n.d.-b); NABH (2022) AAC.3"),
       ("5 Early warning score", "Royal College of Physicians (2017)"),
       ("6 Refusal", "NABH (2022) PRE.2")],
  fill=["Time limit for first assessment: emergency patients", "Time limit: admitted patients",
        "Time limit: day-care and out-patients", "Who is called for a raised early warning score",
        "Nearby hospital with critical care, and phone number"])
