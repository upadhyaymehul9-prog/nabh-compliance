# -*- coding: utf-8 -*-
"""COP.10 to COP.13 policies and SOPs (SHCO)."""
import engine as E

H = E.H

# ---------------------------------------------------------------- COP.10
P10 = dict(n=10, title="Policy on Anaesthesia Services",
  purpose=["To make sure anaesthesia is given in one safe way, with each patient assessed, watched and recorded.",
           "It applies wherever general or regional anaesthesia is given in " + H + ". Sedation for procedures is "
           "covered under COP.9."],
  topics=[
    ("One safe way", ["Anaesthesia is given only by a qualified anaesthetist, in listed places, by the written procedure."]),
    ("Assessment and plan", ["Every patient is assessed before anaesthesia and a written plan is made."]),
    ("Check just before", ["The patient is assessed again immediately before anaesthesia starts."]),
    ("Consent", ["Informed written consent for anaesthesia is taken, apart from the consent for surgery."]),
    ("Monitoring", ["The patient is monitored without a break while under anaesthesia."]),
    ("Recovery", ["The patient is monitored in recovery and leaves only when written objective criteria are met."]),
    ("Record", ["The type of anaesthesia and the medicines used are written in the patient record."]),
    ("Adverse events", ["Adverse events during anaesthesia are recorded, reviewed and followed by action."]),
  ],
  req=[("COP.10.a", "Commitment*", "Consistent and safe anaesthesia", "2.1"),
       ("COP.10.b", "CORE*", "Pre-anaesthesia assessment and written plan", "2.2"),
       ("COP.10.c", "Commitment", "Assessment just before induction", "2.3"),
       ("COP.10.d", "Commitment", "Informed consent", "2.4"),
       ("COP.10.e", "CORE*", "Monitoring under anaesthesia", "2.5"),
       ("COP.10.f", "Commitment*", "Recovery monitoring and objective discharge", "2.6"),
       ("COP.10.g", "Commitment", "Type and medicines recorded", "2.7"),
       ("COP.10.h", "Achievement", "Adverse events recorded and monitored", "2.8")],
  refs=["PREANAES", "AAMON", "ISAFAST", "KOHLI", "NABH"])

S10 = dict(file="SOP_COP.10.a_to_h_anaesthesia_services.docx", no="«COP/SOP/10A»", short="SOP: Anaesthesia",
  title="Anaesthesia Services", codes="COP.10.a to COP.10.h",
  purpose="To give the steps before, during and after anaesthesia. Fasting follows the Indian Society of "
          "Anaesthesiologists. Monitoring follows a British guideline. The anaesthetist in charge approves this "
          "procedure.",
  sections=[
    ("Pre-anaesthesia assessment and plan", [("steps", [
      "Read the records. Ask about illnesses, medicines, allergy, earlier anaesthesia and fasting.",
      "Examine at least the airway, lungs and heart.",
      "Order only the tests this patient needs.",
      "Write the plan: type of anaesthesia, airway plan, special monitoring, blood arrangement, care after surgery "
      "and the back-up plan.",
      "Explain fasting and which medicines to take or stop."]),
      "In an emergency, do what time allows and record what could not be done and why."]),
    ("Fasting before anaesthesia", [("table", [["Patient and food", "Stop before anaesthesia"],
        ["Adult or pregnant woman: clear liquid (less than 450 ml)", "2 hours"],
        ["Adult or pregnant woman: milk, tea, buttermilk", "4 hours"],
        ["Adult or pregnant woman: light meal", "6 hours"],
        ["Adult or pregnant woman: heavy meal", "10 hours or more"],
        ["Child: water (up to 3 ml/kg)", "1 hour"],
        ["Child: other clear liquid (up to 3 ml/kg)", "2 hours"],
        ["Child: breast milk", "4 hours"],
        ["Child: formula or other milk, light meal", "6 hours"]], [115, 50]),
      "These times are for planned cases. The anaesthetist decides for patients at higher risk of aspiration and "
      "for emergencies. Do not keep patients fasting longer than needed."]),
    ("Consent", [("bul", [
      "The anaesthetist or a member of the team explains the type of anaesthesia, benefits, risks, other choices and "
      "what happens if it is refused, in a language the patient understands.",
      "The patient signs. For a child, or a patient who cannot decide, the parent, guardian or relative signs.",
      "Consent for anaesthesia is separate from consent for surgery."])]),
    ("Just before induction", [("steps", [
      "Confirm identity, procedure, site marking and both consents.",
      "Check the anaesthesia machine, medicines, suction, airway equipment and oxygen supply.",
      "Attach the pulse oximeter and see that it works.",
      "Check again: allergy, difficult airway or aspiration risk, and risk of blood loss over 500 ml (7 ml/kg in a "
      "child).",
      "Assess the patient again, record pulse, blood pressure and oxygen saturation, and note any change from the "
      "plan."])]),
    ("Monitoring during anaesthesia", [
      "An anaesthetist stays with the patient throughout, until handover.",
      ("table", [["Type", "Minimum monitoring"],
        ["General anaesthesia", "ECG, pulse oximeter, blood pressure, capnography (waveform), inspired and expired "
                                "oxygen, temperature before and every 30 minutes, anaesthetic gas level when used"],
        ["Regional anaesthesia", "ECG, blood pressure and pulse oximeter from before the block until at least 30 "
                                 "minutes after; capnography if the patient may not respond to voice"],
        ["When muscle relaxant is used", "Nerve stimulator monitoring until recovery of strength is confirmed "
                                         "(train-of-four ratio above 0.9)"]], [50, 115]),
      "Set alarm limits for the patient and keep alarms on. Record heart rate, blood pressure, oxygen saturation and "
      "carbon dioxide at least every 5 minutes."]),
    ("Transfer and recovery", [
      "Move the patient with an experienced person, oxygen and at least ECG, pulse oximeter and blood pressure "
      "monitoring. Hand over in writing and by word.",
      "Monitor in recovery until discharge. A patient leaves recovery with a modified Aldrete score of 9 or 10 and "
      "with the airway, breathing, circulation, pain, vomiting and bleeding acceptable to the anaesthetist. The "
      "score table is in the sedation procedure (COP.9)."]),
    ("Records and adverse events", [("bul", [
      "Record the planned and actual type of anaesthesia, every medicine with dose and time, fluids, blood loss and "
      "events. If the plan changed, write why.",
      "Record events such as difficult or failed airway, aspiration, low oxygen, severe low blood pressure, "
      "allergic collapse, awareness, nerve injury and cardiac arrest.",
      "Treat first. Then record, report, tell the patient or family, review each month and take action."])]),
  ],
  refs=["PREANAES", "ISAFAST", "AAMON", "ALDRETE", "WHOSSC", "KOHLI"],
  map=[("Pre-anaesthesia assessment and plan", "American Society of Anesthesiologists Task Force (2012)"),
       ("Fasting before anaesthesia", "Dongare et al. (2020)"),
       ("Consent", "Samira Kohli v. Dr. Prabha Manchanda (2008)"),
       ("Just before induction", "World Health Organization (2009)"),
       ("Monitoring; Transfer and recovery", "Klein et al. (2021); Aldrete (1995)"),
       ("Records and adverse events", "NABH (2022), COP.10.g and COP.10.h")],
  fill=["Anaesthetist in charge", "Places where anaesthesia is given", "Types of anaesthesia we offer",
        "Who reviews adverse events and how often"])

# ---------------------------------------------------------------- COP.11
P11 = dict(n=11, title="Policy on Clinical Procedures and Operation Theatre",
  purpose=["To make sure procedures and operations are done safely, on the right patient and the right site.",
           "It applies to the operation theatres and procedure rooms of " + H + "."],
  topics=[
    ("Consistent and safe", ["Procedures are done only by authorised persons, in listed places, by written procedures."]),
    ("Before surgery", ["Every surgical patient has an assessment, a written diagnosis and written instructions."]),
    ("Consent", ["The doctor takes informed written consent for the named procedure before it is done."]),
    ("Right patient, site and procedure", ["The surgical safety checklist is used aloud, for every case."]),
    ("Standard precautions", ["Standard infection control precautions are followed by everyone."]),
    ("Notes and after-care", ["The procedure note, monitoring and after-care plan are written accurately."]),
    ("Theatre readiness", ["Theatres have the facilities, equipment, instruments and supplies needed."]),
    ("Quality assurance", ["Theatre safety is measured, reviewed and improved."]),
    ("Organ transplant", ["No removal, storage or transplant of organs or tissues is done without registration under "
                          "the law. No money dealing in organs is allowed."]),
    ("Organ donation awareness", ["Patients, families and staff are made aware of organ donation. In the ICU, the "
                                  "family of a brain-stem dead patient is told of the option to donate."]),
  ],
  req=[("COP.11.a", "Commitment*", "Consistent and safe procedures", "2.1"),
       ("COP.11.b", "Commitment", "Pre-operative assessment, diagnosis, instructions", "2.2"),
       ("COP.11.c", "Commitment", "Consent by the doctor", "2.3"),
       ("COP.11.d", "CORE*", "Prevent wrong patient, site and surgery", "2.4"),
       ("COP.11.e", "Commitment", "Standard precautions", "2.5"),
       ("COP.11.f", "Commitment", "Notes, monitoring and plan", "2.6"),
       ("COP.11.g", "Commitment", "Theatre facilities and supplies", "2.7"),
       ("COP.11.h", "Achievement*", "Quality assurance programme", "2.8"),
       ("COP.11.i", "CORE", "Transplant lawful and ethical", "2.9"),
       ("COP.11.j", "CORE", "Organ donation awareness", "2.10")],
  refs=["WHOSSC", "KOHLI", "NCDC", "THOA", "THOR", "NABH"])

S11 = dict(file="SOP_COP.11.a_to_j_procedures_operation_theatre.docx", no="«COP/SOP/11A»",
  short="SOP: Procedures and theatre", title="Clinical Procedures and Operation Theatre", codes="COP.11.a to COP.11.j",
  purpose="To give the steps for safe procedures and operations, using the World Health Organization surgical safety "
          "checklist, and the duties for organ donation.",
  sections=[
    ("Before surgery", [("bul", [
      "The surgeon assesses the patient and writes the diagnosis and the planned operation with side or level.",
      "Write and explain instructions: fasting, medicines to take or stop, tests, blood arrangement and skin "
      "preparation. Fasting times are in the anaesthesia procedure (COP.10)."])]),
    ("Consent", [("bul", [
      "The doctor who treats the patient, or a member of the team, explains the condition, the procedure and its "
      "purpose, benefits, risks, other choices and the risk of refusing.",
      "Consent is for the named procedure. Consent for a test does not cover an operation.",
      "An extra procedure needs fresh consent, unless it is needed to save life or protect health and cannot wait "
      "until consent can be taken."])]),
    ("Surgical safety checklist", [
      "One named person reads it aloud. The team stops until each part is complete.",
      ("table", [["When", "Check"],
        ["Sign In: before anaesthesia", "Identity, site, procedure and consent; site marked; anaesthesia machine and "
         "medicines; pulse oximeter; allergy; difficult airway; blood loss risk"],
        ["Time Out: before cutting", "Team names and roles; patient, procedure and site; antibiotic given in the last "
         "60 minutes when needed; expected problems; sterility confirmed; equipment; images displayed"],
        ["Sign Out: before leaving", "Name of procedure; instrument, sponge and needle counts; specimen labels read "
         "aloud; equipment problems; concerns for recovery"]], [45, 120]),
      "The surgeon marks the site with a lasting marker when there is a side, or more than one structure or level. "
      "Any mismatch stops the case until it is solved. Use the same checks, as far as they apply, for procedures "
      "outside the theatre."]),
    ("Standard precautions", [("bul", [
      "Surgical hand antisepsis, sterile gown and gloves, mask, cap and eye protection.",
      "Keep the sterile field. Use only sterile instruments with passed indicators.",
      "Handle sharps safely. Clean the theatre between cases and sort waste by colour code."])]),
    ("Notes and after-care", [("bul", [
      "Before the patient leaves the theatre area, write: procedure and side, surgeons and anaesthetist, findings, "
      "what was done, implants, specimens, blood loss, counts and complications.",
      "Write the after-care plan: observations and how often, fluids, medicines, wound and drains, diet, movement, "
      "warning signs and who to call."])]),
    ("Theatre readiness and quality", [("bul", [
      "Before the day's list, check lights, table, suction, diathermy, anaesthesia machine, monitors, sterile sets "
      "and implants. Do not start a case that lacks an essential item.",
      "Measure each month: checklist done in real time, consent before the procedure, cancellations after the "
      "patient arrived, wrong patient or site events and near misses, surgical site infections and unplanned return "
      "to theatre. Record action, owner and date."])]),
    ("Organ transplant", [
      "A hospital may not start removal, storage or transplant of any human organ unless it is registered under the "
      "Act, and registration needs a transplant coordinator. Taking or giving money for an organ is a crime. If we "
      "are not registered, we do none of these and refer the patient to a registered centre."]),
    ("Organ donation", [("bul", [
      "In a hospital with an ICU, the doctor, with the transplant coordinator if there is one, asks after brain-stem "
      "death is certified whether the person had agreed to donate. If not, the family is told of the option. The 2014 "
      "Rules apply this to ICU doctors even in hospitals that are not registered.",
      "Brain-stem death is certified only as in the ICU procedure (COP.6).",
      "By law, a registered medical practitioner may remove the eyes of a dead donor at any place, for treatment "
      "purposes. After a death, our staff tell the family about eye donation and call the eye bank if they agree.",
      "Display donation posters. Hold awareness sessions for staff and public, and record them."])]),
  ],
  refs=["WHOSSC", "KOHLI", "NCDC", "BMW", "THOA", "THOR"],
  map=[("Before surgery", "NABH (2022), COP.11.b"),
       ("Consent", "Samira Kohli v. Dr. Prabha Manchanda (2008)"),
       ("Surgical safety checklist; Notes and after-care", "World Health Organization (2009)"),
       ("Standard precautions; Theatre readiness and quality", "National Centre for Disease Control (2020); Ministry of Environment, Forest and Climate Change (2016)"),
       ("Organ transplant", "Transplantation of Human Organs and Tissues Act, 1994, §§ 14, 19"),
       ("Organ donation", "Act, §§ 3(1A), 14; Rules, 2014, r. 5")],
  fill=["Theatres and procedure rooms, and procedures allowed in each", "Who leads the checklist",
        "Are we registered for organ removal or transplant (yes / no, number)", "Nearest eye bank and phone number",
        "State or regional organ transplant organisation contact"])

# ---------------------------------------------------------------- COP.12
P12 = dict(n=12, title="Policy on Patients at Higher Risk",
  purpose=["To find patients who are more likely to be harmed, and protect them.",
           "It applies to all patient areas of " + H + "."],
  topics=[
    ("Vulnerable patients", ["Vulnerable patients are identified at first contact and given extra care."]),
    ("Safe environment", ["Their surroundings are safe, secure and easy to use."]),
    ("Falls", ["Every inpatient is assessed for risk of falling and the risk is reduced."]),
    ("Pressure ulcers", ["Every inpatient is assessed for risk of bed sores and the skin is protected."]),
    ("Deep vein thrombosis", ["Every inpatient is assessed for risk of clots and of bleeding, and a doctor decides "
                              "on prevention."]),
    ("Restraint", ["Restraint is the last choice, ordered, watched, recorded and removed as soon as possible. It is "
                   "never a punishment or a way to manage with less staff."]),
  ],
  req=[("COP.12.a", "Commitment*", "Vulnerable patients identified and managed", "2.1"),
       ("COP.12.b", "Commitment", "Safe and secure environment", "2.2"),
       ("COP.12.c", "CORE", "Risk of falls", "2.3"),
       ("COP.12.d", "CORE", "Risk of pressure ulcers", "2.4"),
       ("COP.12.e", "CORE", "Risk of deep vein thrombosis", "2.5"),
       ("COP.12.f", "Commitment*", "Restraints", "2.6")],
  refs=["MORSE", "AHRQPU", "VTE", "PADUA", "CAPRINI", "MHCA", "RAVEESH", "RPWD", "NABH"])

S12 = dict(file="SOP_COP.12.a_to_f_higher_risk_patients.docx", no="«COP/SOP/12A»", short="SOP: Higher risk patients",
  title="Patients at Higher Risk", codes="COP.12.a to COP.12.f",
  purpose="To give the steps for protecting vulnerable patients and preventing falls, pressure ulcers and clots, and "
          "for safe restraint.",
  sections=[
    ("Vulnerable patients and their surroundings", [
      "Mark as vulnerable: children, the elderly, pregnant women, persons with disability or mental illness, "
      "unconscious, sedated or confused patients, patients who cannot move or speak for themselves, and others the "
      "doctor or nurse names.",
      ("bul", ["Put the bed where staff can see it. Keep the bed low and locked, and the call bell and water within "
               "reach.",
               "Give barrier-free access and priority to persons with disability.",
               "Check identity bands. Involve a family member or carer.",
               "If a patient is missing, search at once and inform the doctor in charge, the family and the police.",
               "Child protection steps are in the paediatric procedure (COP.8)."])]),
    ("Falls", [
      "Assess on admission, on transfer, when the condition changes and after a fall, using the Morse Fall Scale.",
      ("table", [["Item", "Points"],
        ["Has fallen before", "No 0; yes 25"],
        ["Has a second medical diagnosis", "No 0; yes 15"],
        ["Walking aid", "None, bed rest or nurse help 0; crutch, stick or walker 15; holds furniture 30"],
        ["Intravenous line", "No 0; yes 20"],
        ["Walking", "Normal, bed rest or wheelchair 0; weak 10; impaired 20"],
        ["Mind", "Knows own limits 0; overestimates or forgets limits 15"]], [55, 110]),
      "The hospital sets the score that means high risk, and acts on each risk item whatever the total.",
      ("bul", ["Bed low and locked, call bell within reach, good light, no clutter, non-slip footwear.",
               "Help to the toilet. Do not leave a high-risk patient alone there or during transfer.",
               "Review medicines that cause dizziness. Teach the patient and family to call for help.",
               "After a fall: examine, treat, inform the doctor and family, record and find the cause."])]),
    ("Pressure ulcers", [
      "Check the whole skin on admission and at the set interval: warmth, colour, moisture, firmness and any break. "
      "Score the risk with the Braden Scale. It has six parts. In every part a lower number means more risk. Add "
      "the six numbers. A total of 18 or less means at risk.",
      ("table", [["Part (score)", "What the nurse judges"],
        ["Sensation (1 to 4)", "Can the patient feel discomfort from pressure and tell you?"],
        ["Moisture (1 to 4)", "How often is the skin wet from sweat, urine or stool?"],
        ["Activity (1 to 4)", "Is the patient in bed, in a chair, or walking?"],
        ["Mobility (1 to 4)", "Can the patient change body position without help?"],
        ["Nutrition (1 to 4)", "How much food does the patient usually take?"],
        ["Friction and shear (1 to 3)", "Is the skin dragged or does the patient slide down when moved?"]], [55, 110]),
      ("bul", ["Change position of a bed-bound patient every 1 to 2 hours and record it.",
               "A patient in a chair shifts weight often and is helped to stand regularly.",
               "Keep skin clean and dry, avoid dragging, use pressure-relieving surfaces and feed well.",
               "Record any sore present on admission, with site and size. Report a new one as an incident."])]),
    ("Deep vein thrombosis", [
      "Assess on admission and again when the condition changes. Use the Padua score for medical patients and the "
      "Caprini score for surgical patients.",
      ("table", [["Padua risk factor", "Points"], ["Active cancer (spread, or chemotherapy or radiotherapy in the last 6 months)", "3"],
        ["Earlier deep vein clot or lung clot", "3"], ["Reduced mobility (in bed for 3 days or more)", "3"], ["Known clotting disorder", "3"],
        ["Injury or surgery in the last month", "2"], ["Age 70 or more", "1"], ["Heart or breathing failure", "1"],
        ["Heart attack or stroke due to a blocked vessel", "1"], ["Acute infection or rheumatic disorder", "1"],
        ["Obesity (BMI 30 or more)", "1"], ["Hormone treatment", "1"]], [125, 40]),
      "Padua 4 or more is high risk. For a surgical patient, add every Caprini item that applies.",
      ("table", [["Points each", "Caprini items"],
        ["1", "Age 41 to 60; BMI over 25; minor surgery; major surgery in the last month; swollen legs; varicose "
              "veins; pregnancy or just after birth; contraceptive pill or hormone therapy; past unexplained or "
              "repeated pregnancy loss; sepsis, serious lung disease such as pneumonia, or heart failure in the "
              "last month; heart attack; poor lung function; medical patient on bed rest; inflammatory bowel disease"],
        ["2", "Age 61 to 74; keyhole joint surgery; laparoscopy or general surgery over 45 minutes; cancer; plaster "
              "cast; in bed over 72 hours; central venous line"],
        ["3", "Age 75 or more; earlier deep vein or lung clot; clot in the family; known clotting disorder (such as "
              "factor V Leiden, prothrombin 20210A, lupus anticoagulant, anticardiolipin antibody, high "
              "homocysteine); low platelets caused by heparin"],
        ["5", "Stroke in the last month; hip, pelvis or leg fracture; planned joint replacement of the leg; recent "
              "spinal cord injury; multiple injuries"]], [25, 140]),
      "A Caprini total of 0 to 1 is low risk and 5 or more is high. Published versions group 2 to 4 differently, "
      "so the surgeon decides for these totals.",
      ("bul", ["The doctor checks bleeding risk before any blood thinner. When bleeding risk is high, use only "
               "mechanical methods and review.",
               "Encourage early walking. Use compression stockings or a pneumatic compression device when ordered.",
               "The doctor chooses the medicine, dose and duration, and checks kidney function.",
               "Tell the doctor at once about a swollen, painful, warm or red leg, sudden breathlessness, chest pain "
               "or coughing blood."])]),
    ("Restraint", [("steps", [
      "First try other ways: talk, treat pain and other causes, family presence, close watching.",
      "Use physical restraint only to prevent immediate harm to the patient or others. A doctor writes the order "
      "with reason, type, start and end time. For a person with mental illness, the psychiatrist in charge must "
      "authorise it.",
      "Inform the family or nominated representative. For a person with mental illness this is within 24 hours.",
      "Watch continuously. Record every 15 minutes: behaviour, injury, circulation and breathing. A nurse and the "
      "duty doctor review at least every hour.",
      "Offer fluids, food and toilet.",
      "Remove as soon as the danger has passed. Record the stop time and any injury."])]),
    ("Restraint: rules that always apply", [("bul", [
      "No seclusion or solitary confinement of a person with mental illness.",
      "Never use restraint as punishment, or because staff are short.",
      "A mental health establishment includes every restraint in its monthly report to the Mental Health Review "
      "Board.",
      "Medicine given only to control behaviour is also restraint: it needs an order, watching and a record."])]),
  ],
  refs=["RPWD", "MORSE", "AHRQPU", "VTE", "PADUA", "CAPRINI", "NHSPE", "MHCA", "RAVEESH"],
  map=[("Vulnerable patients and their surroundings", "Rights of Persons with Disabilities Act, 2016, § 25; Morse et al. (1989)"),
       ("Falls", "Morse et al. (1989)"),
       ("Pressure ulcers", "Berlowitz et al. (n.d.)"),
       ("Deep vein thrombosis", "Barbar et al. (2010); National Academy of Medical Sciences (2024); Tsaplin et al. (2021); National Health Service (n.d.)"),
       ("Restraint", "Mental Healthcare Act, 2017, § 97; Raveesh and Lepping (2019)")],
  fill=["Other groups we treat as vulnerable", "Morse score that means high fall risk",
        "How often skin and falls risk are checked again",
        "Types of restraint allowed", "Psychiatrist to call"])

# ---------------------------------------------------------------- COP.13
P13 = dict(n=13, title="Policy on Pain Management, Rehabilitation and Nutrition",
  purpose=["To make sure pain is treated, function is restored where possible, and nutrition needs are met.",
           "It applies to all patient areas of " + H + "."],
  topics=[
    ("Pain", ["Every patient is asked about pain. Pain is assessed with a suitable scale and treated."]),
    ("Adjusting treatment", ["Pain treatment is started and changed according to the patient's need and response."]),
    ("Rehabilitation scope", ["Rehabilitation matches the services we offer. What we cannot give, we refer."]),
    ("Rehabilitation planning", ["The doctor, therapist, nurse, patient and family plan it together."]),
    ("Nutrition screening", ["Admitted patients are screened for nutrition risk, and those at risk are assessed."]),
    ("Therapeutic diet", ["Special diets are planned and provided together by the doctor, dietitian, nurse and "
                          "kitchen."]),
  ],
  req=[("COP.13.a", "Commitment*", "Pain managed effectively", "2.1"),
       ("COP.13.b", "Commitment", "Relief started and adjusted", "2.2"),
       ("COP.13.c", "Commitment*", "Rehabilitation scope", "2.3"),
       ("COP.13.d", "Commitment", "Joint rehabilitation planning", "2.4"),
       ("COP.13.e", "Commitment*", "Nutrition screening and assessment", "2.5"),
       ("COP.13.f", "Commitment", "Therapeutic diet", "2.6")],
  refs=["ISSP", "PAINRX", "WHOREHAB", "RPWD", "NRS", "KONDRUP", "KITCHEN", "NABH"])

S13 = dict(file="SOP_COP.13.a_to_f_pain_rehabilitation_nutrition.docx", no="«COP/SOP/13A»",
  short="SOP: Pain, rehabilitation, nutrition", title="Pain Management, Rehabilitation and Nutrition",
  codes="COP.13.a to COP.13.f",
  purpose="To give the steps for assessing and treating pain, planning rehabilitation, and screening and feeding "
          "patients.",
  sections=[
    ("Pain assessment", [
      "Ask at admission, with each set of observations, and after procedures. The patient's own report counts most.",
      ("bul", ["Adults and older children who can answer: number scale 0 to 10. Mild 1 to 4, moderate 5 to 6, severe "
               "7 to 10.",
               "Record site, type, timing, what makes it better or worse and its effect on sleep and movement.",
               "Adults who cannot answer: look for grimacing, moaning and guarding, and ask the family."]),
      "Young children: use the FLACC scale. Add the five scores (1 to 3 mild, 4 to 6 moderate, 7 to 10 severe).",
      ("table", [["Sign", "0", "1", "2"],
        ["Face", "Calm or smiling", "Sometimes frowns, withdrawn", "Often frowns, tight jaw"],
        ["Legs", "Relaxed", "Restless, tense", "Kicking or drawn up"],
        ["Activity", "Lies quietly", "Squirming", "Arched, stiff or jerking"],
        ["Cry", "No cry", "Moans or whimpers", "Cries steadily, screams"],
        ["Comfort", "Content", "Settles with touch or talk", "Hard to comfort"]], [30, 40, 47, 48])]),
    ("Pain treatment", [("bul", [
      "Treat the cause and give comfort measures: position, rest, support, calm talk, heat or cold if suitable.",
      "The doctor prescribes medicine by the strength of pain, starting from simple pain medicines up to opioids. "
      "For continuing pain give it at regular times, by mouth when possible, with a rescue dose.",
      "Check again after each dose at the set times. Watch sleepiness and breathing with opioids.",
      "Increase, reduce, change or stop according to relief and side effects. Call the doctor if pain stays "
      "moderate or severe."])]),
    ("Rehabilitation", [("bul", [
      "List what we offer, for example physiotherapy, and where we refer for the rest.",
      "The aim is to restore or keep the person's ability for daily life.",
      "The doctor refers. The therapist, doctor, nurse, patient and family set goals, treatment, how often and a "
      "review date, and record them.",
      "Give barrier-free access and priority to persons with disability."])]),
    ("Nutrition screening and assessment", [
      "Screen within 24 to 48 hours of admission. NRS-2002 is one tool for adults.",
      "Give one score for nutrition and one for illness, then add them.",
      ("table", [["Score", "Nutrition", "Illness"],
        ["0", "Normal", "Normal needs"],
        ["1", "Weight loss over 5% in 3 months, or eating 50 to 75% of need in the last week",
         "Hip fracture; long illness, mainly with complications, such as cirrhosis, COPD, dialysis, diabetes or cancer"],
        ["2", "Weight loss over 5% in 2 months, or BMI 18.5 to 20.5 with poor condition, or eating 25 to 50%",
         "Major abdominal surgery, stroke, severe pneumonia, blood cancer"],
        ["3", "Weight loss over 5% in 1 month (over 15% in 3 months), or BMI under 18.5 with poor condition, or eating "
              "0 to 25%", "Head injury, bone marrow transplant, intensive care patient (APACHE score over 10)"]],
        [15, 80, 70]),
      "Add 1 point for age 70 or more. A total of 3 or more means at risk: make a full assessment and a plan. Below 3, "
      "screen again every week. Children are assessed as in the paediatric procedure (COP.8)."]),
    ("Therapeutic diet", [("steps", [
      "The doctor orders the diet type. The dietitian plans a therapeutic diet with the doctor, according to the "
      "illness and food habits.",
      "The nurse sends a diet slip with ward, date, diagnosis and diet type to the kitchen, and informs changes and "
      "nil-by-mouth orders at once.",
      "Label each tray with the patient's name. The nurse confirms it reaches the right patient.",
      "Record what was eaten when it matters, and any refusal. Tell the dietitian.",
      "The dietitian counsels the patient and family."]),
      "The kitchen follows food safety rules: health checks of food handlers, hot food at 60 °C or above, cold food "
      "at 5 °C or below, and recorded quality checks."]),
  ],
  refs=["ISSP", "FLACC", "PAINRX", "WHOREHAB", "RPWD", "NRS", "KONDRUP", "KITCHEN"],
  map=[("Pain assessment", "Chatterjee et al. (2020); Merkel et al. (1997)"),
       ("Pain treatment", "Thota et al. (2020)"),
       ("Rehabilitation", "World Health Organization (n.d.); Rights of Persons with Disabilities Act, 2016, § 25"),
       ("Nutrition screening and assessment", "Kondrup et al. (2003); Narayan et al. (2020)"),
       ("Therapeutic diet", "Ministry of Health and Family Welfare (2022)")],
  fill=["Times for checking pain again after a dose", "Rehabilitation services we offer and hours",
        "Where we refer for other rehabilitation", "Dietitian and how to reach", "Diet types our kitchen provides"])
