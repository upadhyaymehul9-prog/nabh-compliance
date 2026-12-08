# -*- coding: utf-8 -*-
"""AAC.4 (laboratory), AAC.5 (imaging), AAC.6 (safety)."""
H = "«Hospital Name»"

P4 = dict(n=4, title="Policy on Laboratory Services",
  purpose=["To set out how " + H + " provides laboratory tests that are correct, safe and on time, whether done "
           "here or sent outside.",
           "It applies to the laboratory, all staff who collect or carry samples, and the doctors who order tests."],
  topics=[
    ("Scope, space, equipment and staff", [
      "The tests offered match the services of the hospital and are written in a test list.",
      "The laboratory has enough space, equipment and qualified, trained staff for the tests on the list."]),
    ("Samples", [
      "Every test has a written request with the patient's identity, age, location, tests asked, source of the "
      "sample, date and time of collection and clinical details.",
      "Every sample is labelled with at least two unique identifiers.",
      "All samples are handled as infectious.",
      "Samples are carried so that they stay fit for testing and do not harm anyone.",
      "An unfit sample is rejected, recorded, and a new one is asked for.",
      "Samples are kept for a set time and then disposed of as biomedical waste."]),
    ("Reports and turnaround time", [
      "The laboratory fixes a turnaround time for each test and checks how often it is met.",
      "A report shows the patient's identity, collection and reporting times, the laboratory's name and address, "
      "the sample, the result with method, units and reference range, and an authorised signature.",
      "A corrected report is clearly marked as corrected."]),
    ("Critical results", [
      "The laboratory keeps a list of critical values.",
      "A critical result is told to the treating doctor by telephone at the earliest and recorded."]),
    ("Tests sent outside", [
      "Tests we do not do are sent to a laboratory chosen after checking its quality system.",
      "The outside laboratory is reviewed regularly. Our hospital remains responsible to the patient for the "
      "service we arrange."]),
    ("Quality assurance", [
      "Internal quality control is run for the tests we do, and results are acted on.",
      "The laboratory takes part in external quality assessment for its tests as far as possible.",
      "Equipment is calibrated and maintained as the maker or the standard requires, and records are kept."]),
  ],
  req=[("AAC.4.a", "Commitment", "Test list fits the hospital's services", "2.1"),
       ("AAC.4.b", "Commitment", "Enough space, equipment and staff", "2.1"),
       ("AAC.4.c", "Commitment*", "Written method from request to disposal of samples", "2.2"),
       ("AAC.4.d", "Commitment*", "A set time for results", "2.3"),
       ("AAC.4.e", "Commitment*", "Dangerous results reported quickly", "2.4"),
       ("AAC.4.f", "Commitment*", "Outside laboratories chosen on quality", "2.5"),
       ("AAC.4.g", "Commitment*", "A working quality programme", "2.6"),
       ("AAC.4.h", "Commitment*", "Equipment calibrated and maintained", "2.6")],
  refs=["GCLP", "H2", "LQSI", "NABH"])

S4A = dict(file="SOP_AAC.4.c_d_e_lab_specimen_tat_critical_results.docx", no="«AAC/SOP/04A»",
  short="SOP: Samples, Turnaround and Critical Results",
  title="Laboratory Samples, Turnaround Time and Critical Results", codes="AAC.4.c, AAC.4.d, AAC.4.e",
  purpose="This procedure explains how a test is requested, how the sample is collected, labelled, carried, "
          "checked and disposed of, how quickly results are given, and how critical results are told.",
  sections=[
    ("Requesting a test", [("steps", [
      "The doctor writes the request with the patient's name, age, gender, ID number and location, the tests, "
      "the clinical history and provisional diagnosis.",
      "At collection, add the source of the sample, the date and time, and the signature of the person who "
      "collects it."])]),
    ("Collecting and labelling", [("steps", [
      "Check the patient's identity with two details.",
      "Explain the test and check any preparation, such as fasting.",
      "Use standard precautions and the correct container. A closed vacuum system is preferred for blood.",
      "Label the container in front of the patient with name, age, gender, patient ID, test, date and time. "
      "At least two unique identifiers are required.",
      "Put used needles in the sharps container at once."])]),
    ("Carrying the sample", [("bul", [
      "Only trained persons carry samples.",
      "Close containers tightly and carry them in a leak-proof box.",
      "Keep the right temperature, protect samples that are damaged by light, and send without delay.",
      "Record when each sample is received in the laboratory."])]),
    ("Rejecting an unfit sample", [
      "Reject the sample if it is not labelled or the label does not match the request, is leaking, is in the "
      "wrong tube or preservative, is too small, is haemolysed where that affects the test, was not taken "
      "fasting when fasting is needed, or reached too late.",
      ("steps", ["Tell the doctor or ward at once and ask for a new sample.",
                 "Explain to the patient.",
                 "Record the rejection and the reason (AAC.4 Record 02)."])]),
    ("Turnaround time", [
      "Turnaround time is the time from receiving the sample to the report being available.",
      ("steps", ["The laboratory in-charge writes the time for each test, for routine and urgent requests.",
                 "Record receipt and report times (AAC.4 Record 03).",
                 "Review each month how often the time was met, and act on repeated delays."])]),
    ("Reports", [("bul", [
      "Give the patient ID, collection and reporting date and time, laboratory name and address, sample type, "
      "result, method, units and reference or cut-off values.",
      "An authorised person signs the report.",
      "Release a corrected report with a clear comment that it is corrected."])]),
    ("Critical results", [
      "A critical value is a result that may mean danger to the patient and needs quick action.",
      ("steps", [
        "Check the sample and result as the laboratory method requires.",
        "Telephone the treating doctor at once. If the doctor cannot be reached, tell the duty doctor.",
        "Give the patient's two identifiers, the test and the value.",
        "Ask the listener to read the information back, and correct any error.",
        "Record the time, the person told and who called (AAC.4 Record 04)."])]),
    ("Keeping and disposing of samples", [("steps", [
      "Keep samples for the time written in the laboratory's list, under the right storage conditions.",
      "Then put them in the correct colour container shown below.",
      "Hand them to the approved biomedical waste agency and record it (AAC.4 Record 01)."]),
      ("table", [["Container", "What goes in"],
                 ["Yellow bag", "Body tissue; dressings and swabs soiled with blood or body fluid; discarded blood; "
                  "expired medicines; chemical waste; laboratory cultures and specimens of germs, after pre-treatment"],
                 ["Red bag", "Used plastic items: tubing, bottles, intravenous sets, catheters, urine bags, syringes "
                  "without needles, vacuum blood tubes and gloves"],
                 ["White puncture-proof container", "Needles, syringes with fixed needles, scalpels, blades and other "
                  "metal sharps"],
                 ["Blue-marked puncture-proof box", "Broken or discarded glass, including medicine vials and ampoules "
                  "(not those with cytotoxic waste)"]], [40, 125])]),
  ],
  refs=["BMW", "GCLP", "WHOID", "WHOHO"],
  map=[("2 to 5 Request, collection, transport, rejection", "ICMR (2021) §§ 8, 9; WHO Collaborating Centre (2007), Solution 2"),
       ("6 Turnaround time", "ICMR (2021) § 21; NABH (2022) AAC.4"),
       ("7 Reports", "ICMR (2021) § 11"),
       ("8 Critical results", "ICMR (2021) § 11.9; WHO Collaborating Centre (2007), Solution 3 (read-back)"),
       ("9 Keeping and disposal", "ICMR (2021) § 12; Ministry of Environment, Forest and Climate Change (2016), Schedule I")],
  fill=["Laboratory in-charge", "Turnaround times for each test (attach list)", "Critical value list (attach)",
        "How long each sample type is kept", "Biomedical waste agency and phone number"])

S4B = dict(file="SOP_AAC.4.f_g_h_lab_outsourcing_qa_calibration.docx", no="«AAC/SOP/04B»",
  short="SOP: Outside Laboratories, Quality and Calibration",
  title="Outside Laboratories, Quality Assurance and Equipment Care", codes="AAC.4.f, AAC.4.g, AAC.4.h",
  purpose="This procedure explains how an outside laboratory is chosen and watched, how test quality is "
          "controlled, and how laboratory equipment is looked after.",
  sections=[
    ("Choosing and watching an outside laboratory", [("steps", [
      "List the tests we need to send outside.",
      "Ask the laboratory for its registration, any accreditation certificate, and its internal and external "
      "quality control results.",
      "Agree the turnaround time, how samples are carried, and how critical results are told to us.",
      "The management approves the laboratory. Enter it in the register (AAC.4 Record 05).",
      "Review it on the date set, using delays, rejected samples, complaints and quality results.",
      "Keep the reports received from it."])]),
    ("Internal quality control", [
      "Internal quality control means testing material with a known value to check that the method is working.",
      ("steps", [
        "For quantitative tests, run two levels of control once a day.",
        "A laboratory working day and night runs two levels in the busiest hour and one level every 8 hours.",
        "For tests with a positive or negative answer, run positive and negative controls with each run.",
        "Plot the values on a control chart. A value more than 3 standard deviations from the mean means the "
        "run is rejected.",
        "Do not release patient results from a rejected run. Find the cause, correct it and test again.",
        "Check a new lot of reagent before the old lot is finished.",
        "Record the result and action (AAC.4 Record 06)."])]),
    ("External quality assessment", [
      "An outside body sends samples with unknown values. The laboratory tests them like patient samples and "
      "sends back the results.",
      ("steps", ["Enrol for all tests as far as possible, with a provider accredited to ISO/IEC 17043.",
                 "Review each report, act on any result outside the limits, and record the action."])]),
    ("Equipment care and calibration", [
      "Calibration means adjusting or checking an instrument against a known standard.",
      ("steps", [
        "Keep a list of all equipment and a log book for each.",
        "Calibrate as often as the maker or the relevant norm states.",
        "Follow a preventive maintenance plan.",
        "Record every breakdown. Take faulty equipment out of use and label it.",
        "While it is out of use, send tests to an approved laboratory or use a checked back-up instrument.",
        "Return it to use only after it has been checked, and record who cleared it (AAC.4 Record 07)."])]),
  ],
  refs=["GCLP", "LQSI"],
  map=[("2 Outside laboratory", "WHO (n.d.), LQSI tool; NABH (2022) AAC.4"),
       ("3 Internal quality control", "ICMR (2021) § 16"),
       ("4 External quality assessment", "ICMR (2021) § 17"),
       ("5 Equipment", "ICMR (2021) § 6")],
  fill=["Laboratory quality in-charge", "Approved outside laboratories and phone numbers",
        "External quality assessment provider", "Calibration agency", "Review date for outside laboratories"])

P5 = dict(n=5, title="Policy on Imaging Services",
  purpose=["To set out how " + H + " provides imaging that is lawful, safe, of good quality and reported on time.",
           "It applies to X-ray, ultrasound and any other imaging offered here or arranged outside."],
  topics=[
    ("Following the law", [
      "No X-ray equipment is used on patients without a licence for operation from the Atomic Energy "
      "Regulatory Board (AERB).",
      "A Radiological Safety Officer approved by AERB is appointed.",
      "Ultrasound and other techniques covered by the PC-PNDT law are done only in a registered place, by "
      "persons named in the registration, with the required records and notices.",
      "Sex determination and disclosure of the sex of the foetus are never done."]),
    ("Scope, space, equipment and staff", [
      "The imaging offered matches the services of the hospital and is written in a list.",
      "There is enough space, shielding, equipment and qualified, trained staff for it."]),
    ("Reports and turnaround time", [
      "Every examination has a written report by a qualified doctor, in a standard format.",
      "A turnaround time is fixed for each type of examination and checked."]),
    ("Critical findings", [
      "A finding that needs urgent action is told at once and directly to the treating doctor, by phone or in "
      "person, and recorded."]),
    ("Imaging done outside", [
      "Examinations we do not do are sent to a centre chosen after checking its quality system and legal "
      "permissions."]),
    ("Quality assurance and equipment care", [
      "Quality assurance tests of X-ray equipment are done periodically by agencies authorised by AERB.",
      "Images, reports and protocols are reviewed by a peer, inside or outside the hospital, on a sample basis.",
      "Equipment is calibrated and maintained, and records are kept."]),
  ],
  req=[("AAC.5.a", "CORE", "The law is followed", "2.1"),
       ("AAC.5.b", "Commitment", "Imaging list fits the hospital's services", "2.2"),
       ("AAC.5.c", "Commitment", "Enough space, equipment and staff", "2.2"),
       ("AAC.5.d", "Commitment*", "Standard reports within a set time", "2.3"),
       ("AAC.5.e", "Commitment*", "Urgent findings told at once", "2.4"),
       ("AAC.5.f", "Commitment*", "Outside centres chosen on quality", "2.5"),
       ("AAC.5.g", "Commitment*", "A working quality programme", "2.6"),
       ("AAC.5.h", "Achievement", "Sample review of protocols and reports by peers", "2.6"),
       ("AAC.5.i", "Commitment*", "Equipment calibrated and maintained", "2.6")],
  refs=["ACRCOM", "AERB16", "AERB25", "NABH", "PNDT", "PNDTR"])

S5 = dict(file="SOP_AAC.5.d_e_f_g_i_imaging_services.docx", no="«AAC/SOP/05A»", short="SOP: Imaging Services",
  title="Imaging: Reports, Critical Findings, Outside Imaging and Quality",
  codes="AAC.5.a, AAC.5.d to AAC.5.i",
  purpose="This procedure explains the legal checks, reporting, urgent findings, outside imaging, quality "
          "assurance and equipment care for imaging.",
  sections=[
    ("Legal checks", [("bul", [
      "Keep the AERB licence for each X-ray machine and the Radiological Safety Officer's approval on file.",
      "Keep the PC-PNDT registration certificate on display. Every ultrasound machine and every person who "
      "scans must be covered by it.",
      "For a pregnant woman, complete Form F and keep the records for at least two years. If a legal case is "
      "pending, keep them until it ends.",
      "Display the notice in English and the local language that sex determination is not done."])]),
    ("Reporting and turnaround time", [
      "A report gives the patient's identity, the examination, the date and time, the findings, the conclusion "
      "and the name and signature of the reporting doctor.",
      ("steps", ["The imaging in-charge writes the turnaround time for each type of examination.",
                 "Record when the examination is done and when the report is ready (AAC.5 Record 02).",
                 "Review each month how often the time was met."])]),
    ("Critical findings", [("steps", [
      "The reporting doctor tells the treating doctor at once, by phone or in person. Writing it only in the "
      "report is not enough.",
      "If the treating doctor cannot be reached, tell the duty doctor.",
      "Record the finding, date, time, how it was told, who told and who received it (AAC.5 Record 03).",
      "Send the written report as usual."])]),
    ("Imaging done outside", [("steps", [
      "Check the centre's AERB licence or PC-PNDT registration as applicable, any accreditation, and its "
      "quality checks.",
      "Agree turnaround time and how urgent findings reach us.",
      "Enter the centre in the register and review it on the date set (AAC.5 Record 04)."])]),
    ("Quality assurance", [("steps", [
      "Get quality assurance tests of each X-ray machine done by an AERB-authorised agency, periodically and "
      "after major repair, and keep the report.",
      "Check protective aprons, thyroid shields and barriers periodically for their protection.",
      "On a set date, a peer reviews a sample of protocols, images and reports. Record differences and what "
      "was learned (AAC.5 Record 05)."])]),
    ("Equipment care and breakdown", [("steps", [
      "Keep a list and log book for each machine.",
      "Calibrate and service as the maker states.",
      "Take a faulty or failed machine out of use and label it.",
      "Send patients to an approved outside centre until it is cleared.",
      "Record the work and who cleared it (AAC.5 Record 06)."])]),
  ],
  refs=["ACRCOM", "AERB16", "AERB25", "LQSI", "PNDT", "PNDTR"],
  map=[("2 Legal checks", "AERB (2016) § 5; AERB (2025) § 4; PC-PNDT Act §§ 18, 29; Rules 9, 17"),
       ("3 Reporting", "American College of Radiology (2025); NABH (2022) AAC.5"),
       ("4 Critical findings", "American College of Radiology (2025)"),
       ("5 Imaging done outside", "NABH (2022) AAC.5; WHO (n.d.), LQSI tool"),
       ("6 Quality assurance", "AERB (2016) § 5.4; AERB (2025) § 4.7; NABH (2022) AAC.5"),
       ("7 Equipment", "AERB (2025) § 4.7; NABH (2022) AAC.5")],
  fill=["Imaging in-charge", "Radiological Safety Officer", "Turnaround times (attach list)",
        "Critical findings list (attach)", "Approved outside imaging centres and phone numbers",
        "PC-PNDT registration number and validity"])

P6 = dict(n=6, title="Policy on Safety in Laboratory and Imaging Services",
  purpose=["To protect patients, staff and visitors from harm in the laboratory and imaging areas.",
           "It applies to all staff who work in or visit these areas and to patients having tests."],
  topics=[
    ("Laboratory safety programme", [
      "The laboratory has a written safety programme with a named person in charge.",
      "It covers standard precautions, protective equipment, sharps, spills, chemicals, waste, vaccination, "
      "training and incident records."]),
    ("Laboratory staff", [
      "Staff are trained in safe practice and given protective equipment.",
      "Staff who handle samples are vaccinated against hepatitis B, and their antibody level is checked.",
      "Housekeeping staff are protected against tetanus."]),
    ("Screening before imaging", [
      "Before imaging, patients are checked for risks such as possible pregnancy, earlier reaction to contrast, "
      "kidney disease and, for MRI, metal or implants in the body."]),
    ("Radiation and imaging safety", [
      "Radiation workers wear personal monitoring devices and use protective equipment.",
      "Patients and helpers are protected with shielding where needed.",
      "Radiation workers are trained in radiation safety periodically."]),
    ("Signs", [
      "The X-ray room door has the radiation warning symbol, an instruction for women who are or may be "
      "pregnant, and a warning in English, Hindi and the local language.",
      "MRI areas, where present, carry warning signs and entry is controlled.",
      "The PC-PNDT notice is displayed where ultrasound is done."]),
  ],
  req=[("AAC.6.a", "Commitment*", "A working safety programme for the laboratory", "2.1"),
       ("AAC.6.b", "Commitment", "Laboratory staff trained and protected", "2.2"),
       ("AAC.6.c", "Commitment", "Risk check before imaging", "2.3"),
       ("AAC.6.d", "Commitment", "Radiation protection, monitoring and training", "2.4"),
       ("AAC.6.e", "Commitment", "Safety signs where needed", "2.5")],
  refs=["ACRCM", "ACRMR", "AERB16", "AERB25", "GCLP", "NABH", "PNDTR"])

S6 = dict(file="SOP_AAC.6.a_laboratory_safety_programme.docx", no="«AAC/SOP/06A»",
  short="SOP: Laboratory and Imaging Safety",
  title="Safety in Laboratory and Imaging Services", codes="AAC.6.a to AAC.6.e",
  purpose="This procedure gives the daily safety steps for the laboratory and imaging areas.",
  sections=[
    ("Every day in the laboratory", [("bul", [
      "Treat every sample as infectious.",
      "Wear a laboratory coat or gown. Wear gloves when you may touch blood or body fluids, and eye protection "
      "when splashing is possible.",
      "Do not leave the laboratory wearing contaminated protective clothing.",
      "Put needles and sharps straight into the sharps container.",
      "Clean and disinfect work surfaces after any spill and at the end of work.",
      "Segregate waste into the colour containers shown below and hand it to the approved agency."]),
      ("table", [["Container", "What goes in"],
                 ["Yellow bag", "Body tissue; dressings and swabs soiled with blood or body fluid; discarded blood; "
                  "expired medicines; chemical waste; laboratory cultures and specimens of germs, after pre-treatment"],
                 ["Red bag", "Used plastic items: tubing, bottles, intravenous sets, catheters, urine bags, syringes "
                  "without needles, vacuum blood tubes and gloves"],
                 ["White puncture-proof container", "Needles, syringes with fixed needles, scalpels, blades and other "
                  "metal sharps"],
                 ["Blue-marked puncture-proof box", "Broken or discarded glass, including medicine vials and ampoules "
                  "(not those with cytotoxic waste)"]], [40, 125])]),
    ("Spills, splashes and injuries", [
      "For blood and body fluid use 1% sodium hypochlorite: 1 part of 5% solution made up to 5 parts with clean "
      "water. If the solution bought is of another strength, the dilution changes.",
      ("steps", [
        "Warn others and stop work in the area.",
        "Wear gloves and other protective equipment.",
        "Cover the spill with the 1% solution. For a large spill, cover it with absorbent paper or cloth and leave "
        "10 to 20 minutes.",
        "Pick up the material, put it in the infectious waste container, and mop the area with soap and hot water.",
        "Mop the area again with 1% hypochlorite. Wash the mop with detergent and hot water and dry it.",
        "Record what happened, the likely cause and the first aid given (AAC.6 Record 01)."]),
      ("bul", ["Use the solution in a well-aired place. Never mix it with acids. It damages metal.",
               "For a chemical splash on the body or eyes, wash with running water for at least 20 minutes."])]),
    ("Needle prick, cut or blood splash", [("steps", [
      "Wash the wound at once with soap and running water. Do not scrub, squeeze or suck it, and do not put "
      "antiseptic or bleach on it.",
      "For a splash in the eye, rinse with water or normal saline. For the mouth, spit out and rinse several times.",
      "Report at once to the supervisor and then to the doctor on duty, who assesses the risk.",
      "If preventive medicine for HIV (post-exposure prophylaxis) is needed, start it as soon as possible, "
      "preferably within 2 hours. It is not effective after 72 hours. Do not wait for the source patient's test "
      "result to start it.",
      "The doctor also checks the hepatitis B protection of the exposed person.",
      "Record the exposure (AAC.6 Record 01) and arrange follow-up."])]),
    ("Staff protection and training", [("steps", [
      "Vaccinate staff who handle samples against hepatitis B and check the antibody level.",
      "Keep tetanus protection for housekeeping staff.",
      "Record each person's status (AAC.6 Record 02).",
      "Train staff in safe practice, spills and emergencies when they join and periodically."])]),
    ("Screening before imaging", [
      "Ask these questions before the examination and record the answers (AAC.5 Record 01).",
      ("table", [["Examination", "Ask and check", "If yes"],
                 ["X-ray or CT", "Could the patient be pregnant?", "Tell the doctor; delay, change the test, or "
                  "shield and use a low-dose method"],
                 ["Any contrast", "Earlier reaction to contrast, asthma or allergies, kidney disease",
                  "The doctor weighs risk and benefit before contrast is given"],
                 ["MRI", "Pacemaker, implant, clip, metal fragment or other metal",
                  "Do not enter the MRI room until it is confirmed safe"]], [30, 65, 70])]),
    ("If a patient reacts to contrast", [
      "Skip this section if the hospital does not give contrast. The steps are for adults. For children, use the "
      "American College of Radiology's child card.",
      "Call the doctor and keep the intravenous line open. Check pulse, blood pressure, breathing "
      "and oxygen saturation.",
      ("table", [["What you see", "What to do"],
                 ["Hives or red skin only", "Watch, and check vital signs every 15 minutes. If severe or spreading, "
                  "the doctor may give diphenhydramine 50 mg, remembering that it can lower blood pressure."],
                 ["Noisy breathing in (stridor)", "Oxygen 6 to 10 litres a minute by face mask. Adrenaline. Call the "
                  "resuscitation team."],
                 ["Wheeze", "Oxygen as above. Beta-2 agonist inhaler 2 puffs, up to 3 times. If severe or no "
                  "response, adrenaline and call the team."],
                 ["Low blood pressure with fast pulse (anaphylaxis)", "Oxygen as above, raise the legs, run 0.9% "
                  "saline fast. Adrenaline. Call the team."],
                 ["Low blood pressure with slow pulse", "Oxygen as above, raise the legs, run 0.9% saline fast. If "
                  "it does not improve, the doctor gives atropine 0.6 to 1 mg into the vein."]], [50, 115]),
      "Adrenaline into the muscle, adult: 0.3 mg, which is 0.3 mL of the 1 mg/mL solution. The intravenous dose is "
      "different and is given only by a doctor, as on the card. Never give the 1 mg/mL solution into a vein.",
      "If contrast leaks under the skin: raise the arm, apply a cool compress, remove rings and watch. Ask a surgeon "
      "if pain grows or blood flow, feeling or movement gets worse.",
      "If the heart or breathing stops, follow the CPR SOP (COP.3). Keep the adult reaction card in the contrast "
      "room. Record the reaction in the patient record and report it as an incident."]),
    ("Radiation safety", [("bul", [
      "Only authorised persons operate X-ray equipment.",
      "Wear the personal monitoring badge during work and send it for reading as scheduled.",
      "Wear a lead apron of at least 0.25 mm lead equivalence where needed, always with mobile X-ray units.",
      "Keep others out of the room during exposure. A helper who must stay wears protection.",
      "A radiation worker who learns she is pregnant tells the employer and the Radiological Safety Officer."])]),
    ("Signs", [("bul", [
      "Check that the radiation symbol and pregnancy instruction are on each X-ray room door.",
      "Check MRI warning signs and the PC-PNDT notice where these services exist.",
      "Replace damaged or faded signs."])]),
  ],
  refs=["ACRCM", "ACRMR", "AERB16", "AERB25", "AIIMS", "BMW", "GCLP", "NCDC", "PNDTR"],
  map=[("2 Daily laboratory safety", "ICMR (2021) §§ 12, 13"),
       ("2 Waste colours", "Ministry of Environment, Forest and Climate Change (2016), Schedule I"),
       ("3 Spills and injuries", "National Centre for Disease Control (2020), pp. 70, 71, 200; ICMR (2021) § 13"),
       ("4 Needle prick or splash", "All India Institute of Medical Sciences (2017)"),
       ("5 Staff protection", "ICMR (2021) §§ 5.3, 13.3"),
       ("6 Screening", "AERB (2016); American College of Radiology (n.d., 2024)"),
       ("7 Contrast reaction", "American College of Radiology (n.d.), adult contrast reaction card"),
       ("8 Radiation safety", "AERB (2016) §§ 5.4, 6.5.7, 7; AERB (2025) §§ 4.4, 7.3"),
       ("9 Signs", "AERB (2016) § 5.4.1; AERB (2025) § 3.5; PC-PNDT Rules, 1996")],
  fill=["Laboratory safety officer", "Where the spill kit is kept", "Strength of hypochlorite solution we buy and who prepares the 1% solution",
        "Doctor to contact after a needle injury", "Radiation badge service provider"])
