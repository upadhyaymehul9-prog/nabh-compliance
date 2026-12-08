# -*- coding: utf-8 -*-
"""COP.1 to COP.4 policies and SOPs."""
H = "«Hospital Name»"

P1 = dict(n=1, title="Policy on Uniform Care and Telemedicine",
  purpose=["To give every patient the same standard of care for the same condition, wherever in " + H + " it is "
           "given.", "It applies to out-patient, day-care, in-patient, emergency and remote care."],
  topics=[
    ("Knowing the patient", [
      "Every patient is identified by one method across the hospital, using at least two details.",
      "The room or bed number is never used to identify a patient."]),
    ("Following the law", [
      "Care is given as the laws and rules that apply to our services require.",
      "A list of those laws is kept and checked when a service starts, stops or changes."]),
    ("Clinical guidelines", [
      "For common conditions we follow standard treatment guidelines or protocols from government or recognised "
      "professional bodies.",
      "Each guideline in use is listed with its source and date. Old versions are removed.",
      "A doctor may depart from a guideline for a patient's good, and writes the reason."]),
    ("Same care in every area", [
      "Where the same condition is treated in more than one area, the same guideline is used.",
      "The level of monitoring may differ with how sick the patient is."]),
    ("Telemedicine", [
      "The management records in writing whether the hospital offers telemedicine.",
      "If it does, only doctors allowed to do so give remote consultations, and they follow the Telemedicine "
      "Practice Guidelines.",
      "Doctors of other systems of medicine follow the rules of their own council.",
      "Both sides are identified, consent is recorded where needed, records are kept and privacy is protected.",
      "Medicines in Schedule X and narcotic and psychotropic substances are not prescribed by telemedicine."]),
  ],
  req=[("COP.1.a", "CORE", "One way to identify patients, with two details", "2.1"),
       ("COP.1.b", "Commitment", "Care stays within the law", "2.2"),
       ("COP.1.c", "Achievement", "Care follows evidence-based guidelines", "2.3"),
       ("COP.1.d", "Commitment*", "Same condition, same care in every area", "2.4"),
       ("COP.1.e", "Excellence*", "Remote consultation is safe and secure", "2.5")],
  refs=["H2", "NABH", "TELE", "WHOID"])

S1 = dict(file="SOP_COP.1.a_to_e_uniform_care_telemedicine.docx", no="«COP/SOP/01A»", short="SOP: Uniform Care",
  title="Patient Identification, Uniform Care and Telemedicine", codes="COP.1.a to COP.1.e",
  purpose="This procedure explains how patients are identified, how laws and guidelines are kept up to date, and "
          "how a telemedicine consultation is done.",
  sections=[
    ("Identifying the patient", [("steps", [
      "Use the patient's name and the unique ID number. Add date of birth or age if names are alike.",
      "Ask the patient to say their name. Do not ask \"Are you Mr. ...?\"",
      "Match the answer with the record, order or sample label.",
      "Do this before giving a medicine or blood, taking a sample, doing a procedure and moving the patient.",
      "For a patient who cannot speak, use the identity band or another method that does not depend on speaking."]),
      "Check on a sample basis that this is being done (COP.1 Record 01)."]),
    ("The list of laws", [("steps", [
      "List each law or rule that applies, and the service it applies to.",
      "Review the list when a service starts, stops or changes, and on the review date.",
      "Record who reviewed it and when (COP.1 Record 02)."])]),
    ("Clinical guidelines", [("steps", [
      "Each department head chooses guidelines for its common conditions.",
      "Enter the name, source, date and where it is kept (COP.1 Record 03).",
      "When a new version comes, replace it in every area on the same day and remove the old one.",
      "On a set date, check that all areas treating the same condition hold the same version (COP.1 Record 04)."])]),
    ("Telemedicine consultation", [
      "Skip this section if the hospital has recorded that it does not offer telemedicine.",
      ("steps", [
        "The doctor tells the patient their name, qualification and registration number.",
        "Check the patient's name, age, address and phone or other ID. For a child, an identified adult must be "
        "present.",
        "If the patient started the call, consent is taken as given. If we or a health worker started it, take "
        "clear consent and record it.",
        "Choose video, audio or text according to the problem. Use video or call the patient in when you need "
        "to see them.",
        "In an emergency, give first aid advice and send the patient for in-person care at the earliest.",
        "Prescribe only what the guidelines allow for that type of consultation. Never prescribe Schedule X, "
        "narcotic or psychotropic drugs.",
        "Send a signed prescription. Keep the call or chat log, reports used and the prescription.",
        "Record the consultation (COP.1 Record 05)."])]),
  ],
  refs=["H2", "TELE", "WHOID"],
  map=[("2 Identification", "WHO Collaborating Centre (2007), Solution 2"),
       ("3 List of laws", "NABH (2022) COP.1"),
       ("4 Clinical guidelines", "MoHFW (n.d.-b) 10.12; NABH (2022) COP.1"),
       ("5 Telemedicine", "Board of Governors (2020)")],
  fill=["Do we offer telemedicine? (Yes / No)", "Platform used", "Who keeps the list of laws",
        "Date for the guideline check"])

P2 = dict(n=2, title="Policy on Emergency Care, Ambulance and Disasters",
  purpose=["To give quick and lawful care to every emergency patient, and to be ready for epidemics and disasters.",
           "It applies to the emergency area, ambulance services and all staff during a disaster."],
  topics=[
    ("Emergency area", [
      "There is one clearly marked, easy to reach area to receive emergency patients, with trained staff, "
      "equipment and medicines."]),
    ("Emergency care and medico-legal cases", [
      "Treatment to stabilise the patient comes before payment, police or paperwork.",
      "Rules for medico-legal cases may differ from State to State. We check the rules of our State and follow "
      "them."]),
    ("Triage and waiting patients", [
      "Patients are sorted by urgency with the WHO Interagency Integrated Triage Tool.",
      "Waiting patients are checked again, and triaged again if their condition changes."]),
    ("Leaving the emergency area", [
      "Admission, going home or transfer is written down, and the patient is given a discharge note."]),
    ("Dead on arrival or death soon after arrival", [
      "A doctor declares death. State rules on police information and handing over the body are followed.",
      "Each such death is reviewed."]),
    ("Ambulance", [
      "An ambulance of our own or by written arrangement is available to suit our services.",
      "It follows the law, is fit for use, has trained staff and the equipment and medicines for its type.",
      "When a patient is on the way, the emergency area prepares and advises so that treatment starts early."]),
    ("Disasters and epidemics", [
      "A written disaster plan is made after studying the dangers most likely here.",
      "A committee owns the plan, drills are held, and the plan is revised after each drill.",
      "We help the authorities during an epidemic or disaster and send the reports they require."]),
    ("Quality", ["Emergency care is measured, reviewed and improved."]),
  ],
  req=[("COP.2.a", "Commitment", "A marked, equipped emergency area", "2.1"),
       ("COP.2.b", "CORE*", "Lawful emergency and medico-legal care", "2.2"),
       ("COP.2.c", "Commitment*", "Triage guides the start of care", "2.3"),
       ("COP.2.d", "Commitment", "Waiting patients are checked again", "2.3"),
       ("COP.2.e", "Commitment", "Outcome written, discharge note given", "2.4"),
       ("COP.2.f", "Achievement*", "A quality programme", "2.8"),
       ("COP.2.g", "Commitment", "A system for deaths on or soon after arrival", "2.5"),
       ("COP.2.h", "Commitment", "Ambulance access suited to our services", "2.6"),
       ("COP.2.i", "Commitment", "Ambulance fit, staffed, equipped, with medicines", "2.6"),
       ("COP.2.j", "Excellence", "Treatment starts while the patient is on the way", "2.6"),
       ("COP.2.k", "Commitment*", "A written plan for epidemics and disasters", "2.7")],
  refs=["AIS125", "CEA", "H2", "IITT", "KATARA", "NABH", "NDMA"])

S2 = dict(file="SOP_COP.2.a_to_k_emergency_ambulance_disaster.docx", no="«COP/SOP/02A»",
  short="SOP: Emergency, Ambulance and Disaster", title="Emergency Services, Ambulance and Disaster Management",
  codes="COP.2.a to COP.2.k",
  purpose="This procedure explains the work of the emergency area, the ambulance and the hospital's response to "
          "a disaster. Registration, triage signs and transfer are described in the AAC.2 SOPs.",
  sections=[
    ("The emergency area", [("bul", [
      "Keep clear signs from the gate and entrance, in at least two languages.",
      "Keep the way open for stretchers and ambulances.",
      "Check emergency equipment and medicines every shift.",
      "Record the signage check (COP.2 Record 01)."])]),
    ("Receiving a patient", [("steps", [
      "Triage on arrival. Red patients go to resuscitation at once.",
      "Stabilise first. Do not wait for money, identity papers or police.",
      "Register the patient, using a temporary identifier if identity is not known.",
      "Decide if the case is medico-legal. Follow the rules of your State and record it (COP.2 Record 02).",
      "Record the triage colour and the time the doctor saw the patient (COP.2 Record 03)."])]),
    ("Waiting patients", [("steps", [
      "Check waiting patients again at the interval written on the Fill once page, and whenever the patient or "
      "family says they feel worse.",
      "If worse, triage again and call the doctor.",
      "Record each check (COP.2 Record 04)."])]),
    ("Admission, discharge or transfer", [("steps", [
      "The doctor writes the decision and the time.",
      "For a patient going home, give a note with diagnosis, treatment, condition, medicines, follow-up and "
      "when to come back urgently.",
      "For transfer, follow the AAC.2 transfer SOP and send the note.",
      "Record it (COP.2 Record 05)."])]),
    ("Dead on arrival or death soon after arrival", [("steps", [
      "The doctor examines and declares death and records the time.",
      "Follow State rules on police information and handing over the body.",
      "Handle the family with care and privacy.",
      "Report the death to the Registrar of Births and Deaths.",
      "Record it (COP.2 Record 07) and review it in the quality meeting."])]),
    ("Ambulance", [
      "The National Ambulance Code names these types: Type A, medical first responder (does not carry a patient "
      "lying down); Type B, patient transport; Type C, basic life support; Type D, advanced life support.",
      ("steps", [
        "Use Type C for a patient who needs non-invasive airway care or basic monitoring, and Type D for one who "
        "needs invasive airway care or intensive monitoring.",
        "Keep the vehicle's permit, the driver's licence and other legal papers valid.",
        "Check vehicle, oxygen, suction, resuscitation equipment and medicine expiry daily and after each trip "
        "(COP.2 Record 08).",
        "Send staff trained for the patient's condition. Staff in direct patient care are trained in basic CPR.",
        "For a hired service, keep a written agreement and its phone number."])]),
    ("While the patient is on the way", [("steps", [
      "The ambulance staff or sender phones the patient's age, problem, vital signs and expected time.",
      "The doctor gives treatment advice and the emergency area gets ready.",
      "Record treatment given on the way and the handover (COP.2 Record 09)."])]),
    ("Disaster and epidemic plan", [
      "The national guideline for hospital safety asks for the following. A small hospital should size the plan "
      "to its own staff and building.",
      ("steps", [
        "Form a Hospital Disaster Management Committee.",
        "Study which dangers are most likely here and what the hospital can handle.",
        "Set a command structure: one incident commander and named leads, each looking after three to five people.",
        "Name a triage officer, a receiving area and a back-up area for many casualties.",
        "List contacts of staff, district authorities, other hospitals, blood bank and ambulances.",
        "Hold a table-top exercise every quarter, a mass-casualty drill once a year and a ward evacuation drill "
        "once a year.",
        "Write what was learnt and revise the plan within 7 working days of a drill (COP.2 Record 10).",
        "During an epidemic, follow government orders and send the reports asked for."])]),
    ("Quality of emergency care", [("steps", [
      "Choose a few measures, such as time from arrival to doctor, records of medico-legal cases completed, "
      "return visits and deaths soon after arrival.",
      "Review them every month, act and record (COP.2 Record 06)."])]),
  ],
  refs=["AIS125", "CEA", "H2", "IITT", "KATARA", "NDMA"],
  map=[("2 Emergency area", "MoHFW (n.d.-b) 5.2, 10.17"),
       ("3 Receiving", "Parmanand Katara; Clinical Establishments Act § 12(2); WHO (n.d.)"),
       ("4 Waiting patients", "NABH (2022) COP.2; WHO (n.d.)"),
       ("5 Admission, discharge, transfer", "NABH (2022) COP.2"),
       ("6 Deaths", "NABH (2022) COP.2"),
       ("7 Ambulance", "Automotive Research Association of India (2014); MoHFW (n.d.-b) 7.20, 10.16"),
       ("8 On the way", "NABH (2022) COP.2"),
       ("9 Disaster plan", "National Disaster Management Authority (2016) ch. 4; MoHFW (n.d.-b) 9.5, 10.33"),
       ("10 Quality", "NABH (2022) COP.2")],
  fill=["Emergency hours and doctor on duty", "How often waiting patients are checked (by triage colour)",
        "Police station phone number", "Ambulance service, type and phone number", "Incident commander and deputy",
        "District disaster control room number"])

P3 = dict(n=3, title="Policy on Cardio-Pulmonary Resuscitation",
  purpose=["To make sure that a patient whose heart or breathing stops gets trained help at once, at any hour.",
           "It applies to all areas of " + H + " and all staff who care for patients."],
  topics=[
    ("Available at all times", [
      "A resuscitation team is named on every duty roster, and everyone knows how to call it.",
      "All staff in direct patient care are trained in basic life support."]),
    ("Roles and records", [
      "Each member has a role. One person leads.",
      "Times, actions, medicines and the result are recorded."]),
    ("Equipment and medicines", [
      "Resuscitation equipment and emergency medicines are kept ready in the areas where they may be needed."]),
    ("Review", [
      "A committee with doctors, nurses and others studies every resuscitation and acts to prevent gaps."]),
    ("Decisions not to resuscitate", [
      "Any decision to withhold or withdraw treatment follows the law and the end-of-life procedure (COP.6). "
      "Without a valid written decision, resuscitation is started."]),
  ],
  req=[("COP.3.a", "Commitment", "Resuscitation at any hour", "2.1"),
       ("COP.3.b", "Commitment", "Roles followed and events recorded", "2.2"),
       ("COP.3.c", "Commitment", "Equipment and medicines in the needed areas", "2.3"),
       ("COP.3.d", "Commitment", "Team review of every event, with action", "2.4")],
  refs=["CCLS", "H2", "NABH"])

S3 = dict(file="SOP_COP.3.a_to_d_cardio_pulmonary_resuscitation.docx", no="«COP/SOP/03A»", short="SOP: CPR",
  title="Cardio-Pulmonary Resuscitation (Adult and Child)", codes="COP.3.a to COP.3.d",
  purpose="Sections 2 to 6 follow the Indian Resuscitation Council's in-hospital guideline for adults. Use the "
          "adult steps from puberty onwards. Section 7 is for infants and children. Resuscitation of a newborn at "
          "birth has its own steps and is not covered here.",
  sections=[
    ("Recognise and call", [("steps", [
      "Make the place safe without delaying help.",
      "Check if the patient responds. Do not shake hard or move the neck.",
      "Call the resuscitation team and ask for the defibrillator and emergency trolley.",
      "Check pulse and breathing together for 5 to 10 seconds, never more than 10.",
      "Pulse present but not breathing normally: give a breath about every 5 seconds and check again every "
      "2 minutes.",
      "No pulse, or you are not sure: start CPR."]),
      ("h2", "Opening the airway"),
      ("bul", ["Tilt the head back and lift the chin.",
               "If a neck injury is suspected, lift the chin without tilting the head."])]),
    ("CPR", [("bul", [
      "Find the lower end of the breastbone. Put the heel of one hand two fingers above it, the other hand on top, "
      "fingers locked together. Keep the elbows straight and press with your body weight.",
      "Give 30 chest compressions and then 2 breaths, each breath over 1 second.",
      "Compress 5 to 6 cm deep at 120 a minute. Let the chest come back up fully.",
      "Change the person compressing after every 5 cycles, about 2 minutes.",
      "Keep any pause for airway work under 10 seconds.",
      "Once a tube is placed, compress without pause and give 1 breath every 6 seconds."])]),
    ("Defibrillation and medicines", [("steps", [
      "Attach the defibrillator as early as possible. For a shockable rhythm, give a shock and restart CPR at once.",
      "Check the rhythm about every 2 minutes.",
      "Get venous access during CPR. If it fails, use the bone (intraosseous) route if trained.",
      "Give medicines as in the current advanced life support chart fixed on the emergency trolley. The "
      "hospital's physician or anaesthetist approves the chart and updates it when guidelines change.",
      "Look for causes that can be corrected."])]),
    ("Using and caring for the defibrillator", [
      ("h2", "Giving a shock (manual defibrillator, adult)"),
      ("steps", [
        "Switch on the machine. Keep compressions going while pads, paddles or leads are put on.",
        "Place one pad or paddle below the right collar bone, in line with the middle of that bone. Place the "
        "other on the left side of the chest at the apex of the heart, below the armpit.",
        "If the patient has a pacemaker or implanted defibrillator, keep the pad more than 8 cm away from it, or "
        "use another pad position.",
        "Stop touching the patient while the rhythm is read. Keep this pause under 10 seconds.",
        "Shock only ventricular fibrillation or pulseless ventricular tachycardia. Do not shock asystole or "
        "pulseless electrical activity; restart CPR.",
        "Charge while compressions continue.",
        "Remove the oxygen mask, nasal prongs or bag and mask and keep them at least 1 metre from the chest. A bag "
        "or ventilator joined to a tube in the airway may stay joined; point any escaping oxygen away from the chest.",
        "Say clearly that a shock is coming. Check that nobody is touching the patient or the bed. Give the shock.",
        "Restart CPR at once, starting with compressions."]),
      ("h2", "Shock energy"),
      ("table", [["Type of machine", "First shock", "Later shocks"],
                 ["Biphasic", "120 J", "Same or higher, up to 200 J"],
                 ["Monophasic", "360 J", "360 J"]], [55, 40, 70]),
      "If the maker of your machine advises a different energy, follow the maker. Write the type of machine and "
      "its energy on a label on the machine.",
      ("h2", "Checks and maintenance"),
      ("bul", [
        "Check the defibrillator every day, and every shift if the hospital so decides: power, battery charge, "
        "self-test as the maker's manual says, cables, pads or paddles, gel and ECG paper. Record it (COP.3 Record 03).",
        "In casualty, ICU and operation theatre, keep a working standby unit ready in case the main one fails.",
        "Get preventive maintenance and calibration done 2 times a year by a trained service person, including "
        "tests of the energy delivered and the battery. Keep the service reports.",
        "Report a fault at once, label the machine as not working and bring in the standby unit."])]),
    ("After the heart restarts", [("bul", [
      "Adjust oxygen to keep oxygen saturation 95% or more.",
      "Support breathing as needed. If carbon dioxide is monitored, keep end-tidal CO2 at 35 to 40 mmHg.",
      "Monitor blood pressure and keep the mean arterial pressure above 65 mmHg.",
      "If the patient stays unconscious, keep the temperature not above 36 °C and do not actively warm.",
      "Do not give seizure medicine to prevent fits. Treat a fit if it happens.",
      "Get a specialist's opinion on the need for heart or brain treatment.",
      "Move the patient to a high dependency or critical care unit, or arrange transfer."])]),
    ("Infants and children", [
      "Infant means under 1 year (not a newborn at birth). Child means 1 year up to puberty.",
      ("steps", [
        "If there are no signs of life, a trained person may feel for a pulse for no more than 10 seconds. Start "
        "compressions unless a pulse is definitely felt.",
        "Pulse present but breathing absent or poor: give 1 breath every 2 to 3 seconds (20 to 30 a minute).",
        "Heart rate below 60 a minute with poor circulation, even after good breaths with oxygen: start CPR."]),
      ("table", [["Point", "Infant", "Child"],
                 ["Hands", "Heel of one hand, or two thumbs with hands around the chest", "One or two hands"],
                 ["Depth", "One third of the chest, about 4 cm", "One third of the chest, about 5 cm"],
                 ["Rate", "100 to 120 a minute", "100 to 120 a minute"],
                 ["Compressions to breaths", "30:2 alone, 15:2 with two rescuers", "30:2 alone, 15:2 with two rescuers"],
                 ["With a breathing tube", "20 to 30 breaths a minute", "20 to 30 breaths a minute"]], [40, 63, 62]),
      ("bul", [
        "Let the chest come back up fully after each compression.",
        "Manual defibrillator: first shock 2 J per kg, next shocks 4 J per kg. Never above 10 J per kg or the adult "
        "maximum.",
        "Use the largest pads that fit on the chest without touching each other.",
        "With an automatic defibrillator (AED), use child pads or a dose reducer for a child under 8 years. If there "
        "is none, and no manual defibrillator, an adult AED may be used."])]),
    ("Roles and record", [
      ("table", [["Role", "Job"],
                 ["Leader", "Directs, decides, keeps the team in order"],
                 ["Airway", "Opens airway, gives breaths"],
                 ["Compressor (two take turns)", "Chest compressions"],
                 ["Medicines and defibrillator", "Venous access, medicines, shocks"],
                 ["Recorder", "Writes times, actions and medicines"]], [55, 110]),
      "With few staff one person takes more than one role. Record the call and arrival times (COP.3 Record 01) and "
      "the event (COP.3 Record 02)."]),
    ("Emergency trolley", [
      "Keep at least: laryngoscope, endotracheal tubes, oral and nasal airways, bag and mask for adult and child, "
      "suction, oxygen, defibrillator, ECG machine, pulse oximeter and the emergency medicines.",
      ("steps", ["Check every shift or every day, and after every use.",
                 "Replace used or expired items at once and clean reusable items.",
                 "Record the check (COP.3 Record 03)."])]),
    ("Review after the event", [("steps", [
      "The committee studies every event within the time on the Fill once page.",
      "It checks delays, roles, equipment, records and early warning signs that were missed.",
      "It names actions, owners and dates, and follows them to completion (COP.3 Record 04)."])]),
  ],
  refs=["CCLS", "H2", "EQUIP", "ALS25", "PBLS25", "PALS25"],
  map=[("2 to 4 Recognition, CPR, medicines", "Garg et al. (2017)"),
       ("5 Giving a shock and shock energy", "Garg et al. (2017); Soar et al. (2025) for oxygen and implanted devices"),
       ("5 Checks and maintenance", "National Health Systems Resource Centre (n.d.), pp. 12, 18, 38; maker's manual"),
       ("6 After the heart restarts", "Garg et al. (2017)"),
       ("7 Infants and children", "Joyner et al. (2025); American Heart Association & American Academy of Pediatrics "
        "(2025) for heart rate below 60 and manual shock energy"),
       ("8 Roles and record", "NABH (2022) COP.3; Garg et al. (2017)"),
       ("9 Emergency trolley", "MoHFW (n.d.-b) Annexures 3 and 4"),
       ("10 Review", "NABH (2022) COP.3")],
  fill=["How to call the resuscitation team (code and phone)", "Areas that hold an emergency trolley",
        "Review committee members", "Time within which an event is reviewed", "Doctor who approves the drug chart",
        "Type of defibrillator (biphasic or monophasic) and shock energy", "Where the standby defibrillator is kept"])

P4 = dict(n=4, title="Policy on Nursing Care",
  purpose=["To give nursing care that is safe, planned with the rest of the patient's care, and written down.",
           "It applies to all nurses in every area of " + H + "."],
  topics=[
    ("Part of the whole care, and recorded", [
      "Nursing care follows the patient's care plan and is shared with the doctor and others.",
      "Nursing assessment, care given and the patient's response are written in the patient record."]),
    ("Giving out the work", [
      "Patients are given to nurses according to how sick they are and the nurse's training and skill.",
      "Only registered nurses do work that requires registration."]),
    ("Equipment", ["Nurses have enough working equipment for safe care, and can report any shortage."]),
    ("Nursing guidelines", [
      "Written nursing guidelines based on current practice are followed and updated."]),
    ("Professional conduct", [
      "Nurses follow the Indian Nursing Council's code of ethics and professional conduct, and ask for help when "
      "care is beyond their skill."]),
  ],
  req=[("COP.4.a", "CORE*", "Nursing joined with total care and recorded", "2.1"),
       ("COP.4.b", "Commitment", "Work given out by good practice", "2.2"),
       ("COP.4.c", "Commitment", "Right and enough equipment", "2.3"),
       ("COP.4.d", "Excellence*", "Current nursing guidelines in use", "2.4")],
  refs=["H2", "INCODE", "NABH"])

S4 = dict(file="SOP_COP.4.a_to_d_nursing_care.docx", no="«COP/SOP/04A»", short="SOP: Nursing Care",
  title="Nursing Care, Assignment and Records", codes="COP.4.a to COP.4.d",
  purpose="This procedure explains how nursing care is planned, assigned, recorded and supported.",
  sections=[
    ("Planning and recording care", [("steps", [
      "Assess the patient when received in the ward and record vital signs.",
      "List the nursing problems, such as risk of fall or pressure sore, and plan care for each, in line with the "
      "doctor's plan.",
      "Record care when given: date, time, what was done, the response, name and signature.",
      "Do not write in advance and do not copy the last shift's note without checking.",
      "Use the early warning score and call the doctor as in the AAC.3 SOP.",
      "Hand over with SBAR as in the AAC.7 SOP."]),
      "Check a sample of records on a set date (COP.4 Record 01)."]),
    ("Assigning patients", [("steps", [
      "The nurse in charge gives out patients at the start of each shift.",
      "Consider how sick each patient is and the nurse's training and experience.",
      "A new or student nurse works under supervision.",
      "A nurse who is not competent for a task says so and gets help.",
      "Record the assignment (COP.4 Record 02)."])]),
    ("Equipment", [("steps", [
      "Keep a list of equipment needed in each area.",
      "Check it every shift.",
      "Report a shortage or fault at once and record it until solved (COP.4 Record 03)."])]),
    ("Nursing guidelines", [("steps", [
      "The nursing head writes guidelines for common care, with the source and date.",
      "Train nurses on each new or changed guideline and remove old copies.",
      "Keep the register (COP.4 Record 04)."])]),
  ],
  refs=["H2", "INCODE", "SBAR"],
  map=[("2 Planning and recording", "MoHFW (n.d.-b) 10.9, Annexure 7; Indian Nursing Council (n.d.)"),
       ("3 Assigning", "Indian Nursing Council (n.d.) conduct points 2.7, 5.3"),
       ("4 Equipment", "NABH (2022) COP.4"),
       ("5 Guidelines", "Indian Nursing Council (n.d.) conduct points 1.4, 2.1")],
  fill=["Nursing head", "Shift times", "Date for the record check", "Who receives equipment reports"])
