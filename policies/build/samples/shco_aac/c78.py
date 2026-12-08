# -*- coding: utf-8 -*-
"""AAC.7 (continuity of care) and AAC.8 (discharge)."""
H = "«Hospital Name»"

P7 = dict(n=7, title="Policy on Continuity and Team Care",
  purpose=["To keep care connected from arrival to discharge, so that someone is always responsible and no "
           "important information is lost.",
           "It applies to doctors, nurses and all other staff who care for patients."],
  topics=[
    ("One responsible person at every stage", [
      "Every patient has a named qualified person responsible for care at each stage.",
      "The name is written in the record. When that person goes off duty or care moves to another doctor, the "
      "new name is written."]),
    ("Sharing information", [
      "Doctors, nurses and others write in the same patient record, so that the team sees the same facts.",
      "A referral to another department states the question and urgency, and the answer is written in the record.",
      "Patient information is shared only with those who need it, and is kept confidential."]),
    ("Standard handover", [
      "Handover during a shift, between shifts and between units uses one standard method: SBAR (Situation, "
      "Background, Assessment, Recommendation).",
      "SBAR started in the US Navy. Dr M. Leonard and colleagues at Kaiser Permanente adapted it for health care.",
      "The person receiving may ask questions, and repeats back the important points."]),
    ("Safe movement inside the hospital", [
      "A patient is moved inside the hospital only after the doctor or nurse in charge confirms the patient is "
      "fit to move, with the needed escort and equipment.",
      "The receiving area is informed before the patient is moved and takes a handover on arrival."]),
  ],
  req=[("AAC.7.a", "Commitment", "A named qualified person is in charge at each stage", "2.1"),
       ("AAC.7.b", "Commitment", "The care team and referred departments share information", "2.2"),
       ("AAC.7.c", "CORE", "One standard handover method at shifts and moves", "2.3"),
       ("AAC.7.d", "Commitment", "Moves inside the hospital are safe", "2.4")],
  refs=["KUL", "NABH", "NHSSBAR", "SBAR", "WHOHO", "WHOID"])

S7 = dict(file="SOP_AAC.7.a_b_c_d_continuity_multidisciplinary_care.docx", no="«AAC/SOP/07A»",
  short="SOP: Continuity of Care and Handover", title="Continuity of Care, Handover and Internal Transfer",
  codes="AAC.7.a to AAC.7.d",
  purpose="This procedure explains how responsibility is recorded, information is shared, handover is done, and "
          "patients are moved inside the hospital.",
  sections=[
    ("Recording who is responsible", [("steps", [
      "At admission, write the name of the doctor responsible for the patient in the record.",
      "When the doctor goes off duty, write the name of the covering doctor before leaving.",
      "When care passes to another department or doctor, both record the change.",
      "Enter changes in the responsible doctor log (AAC.7 Record 01)."])]),
    ("Sharing information and referrals", [("steps", [
      "Write every note with date, time, name and signature in the patient's record.",
      "For a referral, write the reason, the question, key history and how urgent it is.",
      "The doctor referred to writes the findings and advice in the same record.",
      "A spoken order or result is written down at once, read back to the speaker, and signed later by the "
      "person who gave it (AAC.7 Record 02)."])]),
    ("Handover with SBAR", [
      "Handover means passing information and responsibility from one person or team to another.",
      "SBAR started in the US Navy. Dr M. Leonard and colleagues at Kaiser Permanente adapted it for health care.",
      ("table", [["Letter", "Stands for", "What you say"],
                 ["S", "Situation", "Who the patient is and what is happening now"],
                 ["B", "Background", "The history that matters for this problem"],
                 ["A", "Assessment", "Latest findings, vital signs, early warning score and your view"],
                 ["R", "Recommendation", "What must be done, by whom and by when; pending tests"]], [20, 38, 107]),
      ("steps", [
        "Choose a time and place with as few interruptions as possible.",
        "Check the patient's identity with two details.",
        "Give the information in SBAR order.",
        "The receiver asks questions and repeats back the key points.",
        "Both record the handover with time (AAC.7 Record 03)."])]),
    ("Moving a patient inside the hospital", [("steps", [
      "Decide whether the benefit of the move is greater than its risk.",
      "Inform the receiving area and agree the time.",
      "Check airway, breathing, circulation and consciousness, and secure lines and tubes.",
      "Take the oxygen, monitor, emergency medicines and equipment the patient may need.",
      "Send a trained escort suited to how sick the patient is. A critically ill patient needs a competent "
      "doctor or nurse.",
      "Check identity and hand over with SBAR on arrival.",
      "Record the move (AAC.7 Record 04)."])]),
  ],
  refs=["KUL", "NHSSBAR", "SBAR", "WHOHO", "WHOID"],
  map=[("2 Responsible person", "NABH (2022) AAC.7"),
       ("3 Sharing information", "NABH (2022) AAC.7; WHO Collaborating Centre (2007), Solution 3"),
       ("4 Handover with SBAR", "Shahid and Thomas (2018); NHS Institute (n.d.); WHO Collaborating Centre (2007), Solutions 2 and 3"),
       ("5 Moving inside the hospital", "Kulshrestha and Singh (2016)")],
  fill=["Duty rota and covering doctor arrangement", "Shift change times", "Where the SBAR sheet is kept",
        "Who arranges escort for internal moves"])

P8 = dict(n=8, title="Policy on Discharge and Discharge Summary",
  purpose=["To make sure every patient leaves with a clear written summary and knows what to do next.",
           "It applies to discharge, transfer, leaving against medical advice and death."],
  topics=[
    ("Planned discharge", [
      "Discharge is planned early in the stay.",
      "Special needs after discharge, such as help at home, equipment or a person to give medicines, are "
      "identified and discussed with the patient and family."]),
    ("Who gets a summary", [
      "Every patient leaving the hospital gets a discharge summary, including a patient transferred, one "
      "leaving against medical advice, and the attendant in case of death."]),
    ("What the summary contains", [
      "The treating doctor's name and registration number.",
      "The patient's name, age, gender, contact number if available and unique identification number.",
      "Dates of admission and discharge.",
      "Reason for admission, important history and findings, and diagnosis.",
      "Test results, procedures and operations, medicines and other treatment given.",
      "Condition at the time of leaving."]),
    ("Advice to the patient", [
      "Medicines, follow-up and other instructions are written in a language and form the patient understands, "
      "and explained.",
      "The summary says when and how to get urgent care."]),
    ("Death", [
      "The death summary includes the cause of death.",
      "The cause of death is certified by the doctor on the prescribed certificate. Where the case is "
      "medico-legal, the rules of our State are checked and followed."]),
  ],
  req=[("AAC.8.a", "Commitment", "Everyone leaving gets a summary", "2.2"),
       ("AAC.8.b", "Commitment", "Name, ID number and both dates", "2.3"),
       ("AAC.8.c", "Commitment", "The illness, tests, treatment and condition", "2.3"),
       ("AAC.8.d", "Commitment", "Clear advice on medicines and follow-up", "2.4"),
       ("AAC.8.e", "Achievement", "How to get urgent help", "2.4"),
       ("AAC.8.f", "Commitment", "Cause of death where the patient died", "2.5"),
       ("AAC.8.g", "Excellence", "Discharge planned ahead, with special needs noted", "2.1")],
  refs=["H1", "H2", "MCCD", "NABH"])

S8 = dict(file="SOP_AAC.8.a_to_g_discharge_process_summary.docx", no="«AAC/SOP/08A»", short="SOP: Discharge",
  title="Discharge Process and Discharge Summary", codes="AAC.8.a to AAC.8.g",
  purpose="This procedure explains how discharge is planned and carried out, what the summary contains, and "
          "what is done when a patient leaves against advice or dies.",
  sections=[
    ("Planning ahead", [("steps", [
      "Write the expected day of discharge in the care plan and update it.",
      "Ask who will look after the patient at home, and note special needs.",
      "Arrange what is needed and teach the patient or family.",
      "Record it (AAC.8 Record 05)."])]),
    ("On the day of discharge", [("steps", [
      "The treating doctor examines the patient and decides discharge.",
      "The doctor writes the discharge summary.",
      "Check the patient's identity with two details.",
      "Explain the medicines, follow-up and warning signs. Ask the patient or family to say them back.",
      "Give the summary and reports, and record the time (AAC.8 Record 01)."])]),
    ("Contents of the discharge summary", [
      ("table", [["Part", "What to write"],
        ["Doctor", "Treating doctor's name and registration number"],
        ["Patient", "Name, age, gender, contact number if available, unique ID number"],
        ["Dates", "Date of admission and date of discharge"],
        ["Illness", "Reason for admission, history, findings, diagnosis"],
        ["Care given", "Test results, procedures, operations, medicines and other treatment"],
        ["Condition", "Condition when leaving"],
        ["Advice", "Medicines with dose and duration, other instructions, follow-up date and place"],
        ["Urgent care", "Warning signs, when to come at once, phone number and place"]], [35, 130]),
      "Write in simple words the patient can understand. Check completeness on a sample of summaries on a set "
      "date (AAC.8 Record 02 and Record 03)."]),
    ("Leaving against medical advice", [("steps", [
      "A senior doctor explains the illness, the risks of leaving and other choices.",
      "Record what was explained and the patient's or relative's decision, with signatures.",
      "Give the discharge summary with advice and urgent care instructions."])]),
    ("Death", [("steps", [
      "A doctor examines and records the time of death.",
      "The doctor completes the cause of death certificate in the prescribed form, giving the chain of causes "
      "and not only the way of dying such as heart failure.",
      "Write the death summary, including the cause of death, and give it to the attendant.",
      "If the death is medico-legal, check the rules of your State and follow them.",
      "Report the death to the Registrar of Births and Deaths and record it (AAC.8 Record 04)."])]),
  ],
  refs=["H1", "H2", "MCCD", "WHOID"],
  map=[("2 Planning ahead", "NABH (2022) AAC.8"),
       ("3 Day of discharge", "MoHFW (n.d.-a, n.d.-b); WHO Collaborating Centre (2007), Solution 2"),
       ("4 Contents", "MoHFW (n.d.-a, n.d.-b); NABH (2022) AAC.8"),
       ("5 Against medical advice", "MoHFW (n.d.-a, n.d.-b); NABH (2022) AAC.8"),
       ("6 Death", "Office of the Registrar General, India (2012); MoHFW (n.d.-a, n.d.-b)")],
  fill=["Who prepares and who signs the discharge summary", "Phone number for urgent advice after discharge",
        "Languages in which advice is given", "Day or date for checking summaries"])
