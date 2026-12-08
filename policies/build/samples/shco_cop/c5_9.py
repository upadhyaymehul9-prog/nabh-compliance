# -*- coding: utf-8 -*-
"""COP.5 to COP.9 policies and SOPs (SHCO)."""
import engine as E

H = E.H
SC = "Section"

# ---------------------------------------------------------------- COP.5
P5 = dict(n=5, title="Policy on Transfusion of Blood and Blood Components",
  purpose=["To make sure blood and blood components are given only when needed, to the right patient, safely and "
           "within the law.",
           "It applies to every area of " + H + " that orders, stores, carries or transfuses blood."],
  topics=[
    ("Services and law", [
      "We transfuse only the components, and only in the areas, listed in our scope register.",
      "Blood comes only from a licensed blood centre. If we store blood, we hold the State licensing authority's "
      "approval for a blood storage facility.",
      "A hospital transfusion committee oversees transfusion."]),
    ("Safe transfusion", [
      "A doctor prescribes. A doctor or a qualified, trained nurse transfuses and watches the patient.",
      "Two persons check identity and the unit at the bedside before it starts."]),
    ("Rational use", [
      "Blood is used only when the likely benefit is more than the risk. Other treatments are thought of first.",
      "The reason is written for every transfusion."]),
    ("Consent", [
      "Written consent is taken before transfusion, and before any blood donation, in a language the person "
      "understands. The person may refuse."]),
    ("Emergencies", [
      "Blood is made available for emergencies within the time we have set. Urgent release follows the blood "
      "centre's written rule and the treating doctor's signed request."]),
    ("Reactions and learning", [
      "A post-transfusion form is returned for every unit. Suspected reactions are acted on at once, investigated, "
      "reported to the Haemovigilance Programme of India and reviewed."]),
  ],
  req=[("COP.5.a", "Commitment", "Services match our scope and the law", "2.1"),
       ("COP.5.b", "CORE*", "Blood is transfused safely", "2.2"),
       ("COP.5.c", "Commitment*", "Rational use of blood", "2.3"),
       ("COP.5.d", "Commitment", "Consent for transfusion and donation", "2.4"),
       ("COP.5.e", "Commitment*", "Available in emergencies within a set time", "2.5"),
       ("COP.5.f", "Achievement", "Forms collected; reactions analysed and corrected", "2.6")],
  refs=["BLOODSTD", "TMM", "TRRF", "NABH"])

S5 = dict(file="SOP_COP.5.a_to_f_transfusion_blood_blood_components.docx", no="«COP/SOP/05A»",
  short="SOP: Blood transfusion", title="Transfusion of Blood and Blood Components", codes="COP.5.a to COP.5.f",
  purpose="To give the steps for ordering, checking, transfusing and watching, and for acting on a reaction. The "
          "bedside rules follow the national standards for blood centres and blood transfusion services.",
  sections=[
    ("Scope, source and committee", [("bul", [
      "Keep the list of components and areas, the source blood centre and its licence, and our own storage "
      "approval if we have one. A storage approval is valid for two years. Apply for renewal three months before it "
      "ends.",
      "A blood storage facility groups and cross-matches before issue, uses the oldest suitable unit first, keeps "
      "the cold chain and keeps its records for at least 5 years.",
      "The transfusion committee includes doctors who use blood, the management, the blood centre and nursing. It "
      "sets the rules, audits use and reviews reactions."])]),
    ("Decide and take consent", [("steps", [
      "The doctor decides on the patient's condition, not on a fixed haemoglobin number alone. Other treatments "
      "are thought of first.",
      "Write the reason, the component and the amount.",
      "Explain the need, the other choices, and the risks of having and of not having blood. Let the patient ask "
      "questions.",
      "Take written consent. For a minor or an unconscious patient, a parent, legal guardian or next of kin signs. "
      "One consent may cover repeated transfusions in one admission.",
      "A patient may refuse. Record the refusal and tell the treating consultant."]),
      ("h2", "Blood donors"),
      "If we ask relatives to donate, the donation is voluntary and is taken only by a licensed blood centre. The "
      "donor gives written consent after the process and the blood tests are explained, and may refuse."]),
    ("Sample and request", [("bul", [
      "Identify the patient with two details. Write them directly on the sample tube when the sample is taken.",
      "Send the signed request form with the sample.",
      "Bring the unit only when it can be started at once."])]),
    ("Bedside check", [("steps", [
      "Two persons check together, at the bedside.",
      "Ask the patient to say name and date of birth. Match them with the wrist band and the compatibility label.",
      "Match the patient's blood group and ID number, the unit's blood group and donation number, the cross-match "
      "result, any special need and the expiry date or time.",
      "Look at the bag. Do not use it if it leaks, has changed colour or has clots.",
      "Any mismatch: do not start. Return the unit to the blood centre."])]),
    ("Transfuse and watch", [("bul", [
      "Use a new sterile set with a built-in filter. Start as soon as the blood is received.",
      "Finish within 4 hours of the unit leaving controlled storage. Do not use one set for more than 6 hours.",
      "Add no medicine to the bag. Only 0.9% sodium chloride may run with blood.",
      "Red cells and platelets: 1 to 2 ml a minute for the first 15 minutes. Fresh frozen plasma: 2 to 5 ml a "
      "minute for the first 15 minutes. Then as the patient tolerates.",
      "Stay watchful in the first 15 minutes, when serious reactions often show.",
      "Record pulse, blood pressure, temperature and breathing rate before the start, at 15 minutes and at the end "
      "of every unit.",
      "Warm blood only with an approved warmer, never above 37 °C."]),
      "Record the start, any stop and the end times, the amount given and who gave it. Afterwards, the doctor "
      "records whether the transfusion had the wanted effect."]),
    ("If a reaction is suspected", [("steps", [
      "Stop the transfusion. Keep the vein open with normal saline.",
      "Check airway, breathing and circulation. Call the doctor.",
      "Check again that the unit was meant for this patient.",
      "Tell the blood centre at once.",
      "Record temperature, pulse, breathing rate, blood pressure and oxygen saturation.",
      "Send the bag, the set, a clotted sample and an EDTA sample to the blood centre with the reaction form: signs, "
      "time after start, unit number and volume given.",
      "The doctor orders further tests as needed, such as blood count, urine haemoglobin, kidney tests, blood "
      "culture or chest X-ray."]),
      "In an unconscious or anaesthetised patient look for fever, fast pulse, low blood pressure, falling oxygen "
      "level, unusual bleeding and dark urine."]),
    ("Emergency supply", [("bul", [
      "The hospital sets the time within which blood must reach the patient, and records the actual time each time.",
      "When delay may risk life, the treating doctor gives a signed written request. The blood centre may release "
      "blood before the tests are complete.",
      "If the patient's group is not known, group O Rh(D) negative red cells are used if available, otherwise "
      "O Rh(D) positive, as a life-saving measure. Record the event.",
      "The compatibility test is still completed. If it shows a problem, stop the transfusion at once.",
      "If the set time is missed, tell the treating doctor, and refer the patient if needed."])]),
    ("Forms, reporting and review", [("bul", [
      "Send the post-transfusion form back to the blood centre for every unit, with or without a reaction.",
      "The blood centre reports reactions to the Haemovigilance Programme of India on its reporting form. We give "
      "it the details.",
      "The transfusion committee reviews every reaction, near miss and wrong transfusion, and records corrective "
      "and preventive action, with owner and date."])]),
  ],
  refs=["BLOODSTD", "TMM", "TRRF", "RIYAMI"],
  map=[("Scope, source and committee", "National Blood Transfusion Council (2022), pp. 70–71; (2023), pp. 218–219"),
       ("Decide and take consent", "National Blood Transfusion Council (2022), pp. 26, 56; (2023), p. 164"),
       ("Bedside check; Transfuse and watch", "National Blood Transfusion Council (2022), pp. 56–59"),
       ("If a reaction is suspected", "National Blood Transfusion Council (2023), pp. 202, 209–210; Al-Riyami et al. (2014)"),
       ("Emergency supply", "National Blood Transfusion Council (2022), p. 47"),
       ("Forms, reporting and review", "National Blood Transfusion Council (2022), pp. 57, 68–69; National Institute of Biologicals (n.d.)")],
  fill=["Components we transfuse and areas where we transfuse", "Source blood centre and its licence number",
        "Our blood storage approval number and validity (if any)", "Transfusion committee members and how often it meets",
        "Time within which emergency blood must reach the patient", "Where consent and reaction forms are kept"])

# ---------------------------------------------------------------- COP.6
P6 = dict(n=6, title="Policy on Intensive Care and High Dependency Care",
  purpose=["To make sure critically ill patients are admitted, cared for and discharged fairly and safely.",
           "It applies to the ICU and HDU of " + H + " and to staff who send patients there."],
  topics=[
    ("Admission, discharge and shortage of beds", [
      "Written criteria based on organ failure, need for organ support or expected worsening decide admission and "
      "discharge.",
      "When beds are short, a written, fair and open order of priority is followed."]),
    ("Staff and equipment", [
      "Care follows written guidance, with enough trained staff and working equipment on every shift."]),
    ("Infection control", ["Written infection control practices are followed and checked."]),
    ("Quality assurance", ["Chosen indicators are measured, reviewed and acted on."]),
    ("Counselling", ["The patient and family are counselled at set times and when the condition changes."]),
    ("End-of-life care", [
      "End-of-life care is the same in every area, respects the patient's wishes and dignity, and follows the law.",
      "Life-sustaining treatment is withheld or withdrawn only through the procedure laid down by the Supreme Court."]),
  ],
  req=[("COP.6.a", "Commitment*", "Admission and discharge criteria; bed shortage steps", "2.1"),
       ("COP.6.b", "Commitment", "Guidance, enough staff and equipment", "2.2"),
       ("COP.6.c", "Commitment*", "Infection control practices", "2.3"),
       ("COP.6.d", "Achievement*", "Quality assurance programme", "2.4"),
       ("COP.6.e", "Commitment", "Regular counselling", "2.5"),
       ("COP.6.f", "Commitment*", "Consistent and lawful end-of-life care", "2.6")],
  refs=["ICU", "CC23", "RANA", "NCDC", "BSD", "NABH"])

S6 = dict(file="SOP_COP.6.a_to_f_icu_hdu_care.docx", no="«COP/SOP/06A»", short="SOP: ICU and HDU care",
  title="Intensive Care and High Dependency Care", codes="COP.6.a to COP.6.f",
  purpose="To give the steps for ICU and HDU admission, daily care, discharge and end-of-life care. Admission and "
          "discharge follow the Health Ministry's 2023 guideline.",
  sections=[
    ("Admission", [
      ("h2", "Admit when there is"),
      ("bul", ["A new change in consciousness.", "Unstable circulation.", "A need for breathing support.",
               "A severe acute illness, or expected worsening.", "A major problem during an operation.",
               "Major surgery or injury with high risk."]),
      ("h2", "Do not admit when"),
      ("bul", ["The patient, or next of kin, refuses ICU care after being informed.",
               "A treatment limitation plan, living will or advance directive says no ICU care.",
               "The patient is terminally ill and ICU care is judged to be of no benefit."]),
      ("h2", "While waiting and during transfer"),
      "Stabilise first: secure the airway (a tube if the Glasgow Coma Scale score is 8 or less), give oxygen and "
      "breathing support, support the circulation, correct sugar and dangerous salt levels, and start treatment. "
      "While waiting, monitor blood pressure, heart rate, oxygen saturation, capillary refill, urine output, "
      "consciousness, temperature and blood sugar."]),
    ("When beds are short", [("bul", [
      "The senior ICU doctor on duty decides who gets the bed, using our written order of priority. It is fair, the "
      "same for all, and recorded.",
      "The patient who does not get a bed is monitored and treated where they are, and referred or transferred as "
      "in the transfer procedure (AAC.2) if needed.",
      "Emergency care is not held back for legal formalities."])]),
    ("Staff and equipment", [("bul", [
      "A named doctor leads the unit. The 2023 guideline describes the training expected of an intensivist.",
      "Each shift, the nurse in charge records staff on duty and checks ventilators, monitors, suction, oxygen, "
      "infusion pumps and the defibrillator.",
      "Equipment that is out of order is labelled and replaced. If safe care is not possible, stop new admissions "
      "and tell the doctors."])]),
    ("Infection control", [("bul", [
      "Clean hands before and after every patient contact and before any clean or sterile task.",
      "Use protective equipment according to the risk, and separate patients with infections that can spread.",
      "Follow the care steps for central lines, urinary catheters and ventilators in the national guideline, and "
      "remove each device as soon as it is not needed.",
      "Clean surfaces and equipment as in the infection control manual. Sort waste by the colour code."])]),
    ("Quality assurance", [
      ("bul", ["Measure infections linked to ventilators, central lines and urinary catheters.",
               "Measure the other indicators the hospital chooses.",
               "Review each month with doctors and nurses. Record action, owner and date, and check that it worked."])]),
    ("Counselling", [("bul", [
      "Counsel the family at admission, at least at the set interval, and at any big change.",
      "Cover the condition, the plan, likely outcome, risks, costs and choices. Use simple words and a language they "
      "understand. Record who was there."])]),
    ("Discharge from ICU or HDU", [("bul", [
      "Body functions are back to near normal or to the patient's usual state.",
      "The acute illness is settled and the patient is stable.",
      "The patient or family agree to limit treatment or move to comfort care.",
      "Doctors judge that intensive treatment brings no benefit. This must not be decided by money.",
      "Infection control needs, or the written priority order when beds are short."]),
      "Give a written handover to the receiving team."]),
    ("End-of-life care", [
      "Comfort care continues for every patient: relief of pain and breathlessness, mouth and skin care, privacy, "
      "family presence and religious wishes where possible. Stopping a treatment never means stopping care.",
      ("h2", "Withholding or withdrawing life support"),
      "This applies to a terminally ill patient, or one in a permanent vegetative state, where the Supreme Court's "
      "conditions are met. Tube feeding and fluids count as medical treatment under the same procedure. Get legal "
      "advice, and check any order of your State government.",
      ("steps", [
        "Check whether the patient has a valid advance directive (living will). If there is one, the treating doctor "
        "informs the person or persons named in it. Their consent is needed.",
        "The treating doctor informs the hospital, which forms a Primary Medical Board: the treating doctor and at "
        "least two experts of the specialty with at least five years' experience.",
        "The Board examines the patient and gives its opinion, preferably within 48 hours. Without an advance "
        "directive, the next of kin or guardian is told the pros and cons and must consent in writing.",
        "If it agrees, the hospital forms a Secondary Medical Board: a doctor nominated by the district Chief "
        "Medical Officer and at least two experts who were not on the first Board. It gives its opinion, preferably "
        "within 48 hours.",
        "Before acting, the hospital conveys both Boards' decisions and the consent to the Judicial Magistrate of "
        "the first class.",
        "If either Board does not agree, the family or hospital may approach the High Court."]),
      "Until this is completed, treatment continues. A decision about resuscitation is part of this written "
      "decision and is clearly marked in the record. Active ending of life is not allowed.",
      ("h2", "Brain-stem death"),
      "Brain-stem death is certified on Form 10 by a Board of four: the doctor in charge of the hospital, a "
      "specialist from the approved panel, a neurologist or neurosurgeon, and the treating doctor. If no neurologist "
      "or neurosurgeon is available, the form allows a surgeon or physician with an anaesthetist or intensivist from "
      "the panel. Two sets of tests are done, at least six hours apart in adults. Check what registration your "
      "hospital needs before certifying."]),
  ],
  refs=["ICU", "NCDC", "BMW", "CC23", "RANA", "BSD", "KATARA"],
  map=[("Admission; When beds are short; Discharge", "Directorate General of Health Services (2023)"),
       ("When beds are short (emergency care)", "Parmanand Katara v. Union of India (1989)"),
       ("Staff and equipment", "Directorate General of Health Services (2023)"),
       ("Infection control; Quality assurance", "National Centre for Disease Control (2020); Ministry of Environment, Forest and Climate Change (2016)"),
       ("End-of-life care", "Common Cause (2023); Harish Rana (2026)"),
       ("Brain-stem death", "Transplantation of Human Organs and Tissues Rules, 2014, Form 10")],
  fill=["Number of ICU and HDU beds", "Doctor in charge of the unit", "Nurses per patient on each shift",
        "Order of priority when beds are short", "Other ICU indicators we track", "How often the family is counselled",
        "Doctors who can sit on the Primary Medical Board", "How we reach the district Chief Medical Officer",
        "Judicial Magistrate to be informed", "Are we set up to certify brain-stem death (yes / no)"])

# ---------------------------------------------------------------- COP.7
P7 = dict(n=7, title="Policy on Obstetric Care",
  purpose=["To make sure care in pregnancy, childbirth and after birth is organised and safe for mother and baby.",
           "It applies to all areas of " + H + " that care for pregnant women, mothers and newborns."],
  topics=[
    ("Organised and safe care", [
      "The obstetric services we offer, and those we do not, are written and displayed.",
      "No test or talk is used to find or disclose the sex of the foetus.",
      "Every birth is attended by a skilled person and every birth is registered."]),
    ("High-risk pregnancy", [
      "High-risk cases are identified early. Competent doctors and nurses care for them, or they are referred."]),
    ("Antenatal care", ["Every antenatal assessment includes the mother's nutrition."]),
    ("Perinatal and postnatal monitoring", [
      "Mother and baby are monitored through labour and after birth, and warning signs are acted on."]),
    ("Care for high-risk babies", [
      "Staff and facilities to care for the newborns of high-risk pregnancies are ready before birth, or the mother "
      "is referred before delivery."]),
  ],
  req=[("COP.7.a", "Commitment*", "Obstetric services organised and safe", "2.1"),
       ("COP.7.b", "Commitment", "High-risk cases identified, managed or referred", "2.2"),
       ("COP.7.c", "Commitment*", "Maternal nutrition assessed", "2.3"),
       ("COP.7.d", "Commitment", "Monitoring around and after birth", "2.4"),
       ("COP.7.e", "Commitment", "Neonatal care for high-risk pregnancies", "2.5")],
  refs=["SBA", "STWANC", "NSSK", "PNDT", "RBD", "NABH"])

S7 = dict(file="SOP_COP.7.a_to_e_safe_obstetric_care.docx", no="«COP/SOP/07A»", short="SOP: Obstetric care",
  title="Safe Obstetric Care", codes="COP.7.a to COP.7.e",
  purpose="To give the steps for antenatal care, labour, birth, care after birth and care of the newborn at birth, "
          "following Government of India guidance. The obstetrician in charge approves this procedure.",
  sections=[
    ("Scope and law", [("bul", [
      "Display the obstetric services offered and the referral hospital for the rest.",
      "Never test for, tell or hint at the sex of the foetus. Keep the PC-PNDT registration, forms and records for "
      "every ultrasound.",
      "Report every birth to the local Registrar of Births and Deaths within 21 days. The medical officer in charge "
      "is responsible."])]),
    ("Antenatal visits", [
      "At least four visits, with the first as early as possible, preferably before 12 weeks.",
      "At each visit check weight, blood pressure, pallor, breathing rate, swelling, height of the womb, the baby's "
      "position and heart rate. Test haemoglobin at the first visit and again around 28 weeks, with the other tests "
      "the obstetrician sets.",
      ("h2", "Nutrition of the mother"),
      ("bul", ["Ask what she eats, how often, and about vomiting or food she avoids. Record weight and weight gain.",
               "Haemoglobin below 11 g/dl is anaemia; below 7 g/dl is severe anaemia.",
               "Give folic acid daily from the first visit, and iron with folic acid daily after the first three months. "
               "The doctor treats anaemia with a higher dose.",
               "Advise extra food each day, with protein and iron-rich foods, and rest.",
               "Work out the body mass index (BMI) at the first visit. Below 18.5 or above 30 makes the pregnancy "
               "high-risk."])]),
    ("High-risk pregnancy", [
      "Mark the record clearly. Examples:",
      ("bul", ["Earlier stillbirth, newborn death or three or more abortions in a row.",
               "Earlier eclampsia, operation on the womb or caesarean section.",
               "Rh negative with antibodies, twins, or the baby lying across.",
               "Age under 19 or over 35, or more than four earlier births.",
               "Earlier heavy bleeding after birth, diabetes, or body mass index below 18.5 or above 30.",
               "Blood pressure of 140/90 or higher, haemoglobin below 7 g/dl, bleeding, fever, a medical illness, or "
               "less movement of the baby."]),
      "The obstetrician decides whether we manage the case or refer. Refer early, with a written note, as in the "
      "transfer procedure (AAC.2)."]),
    ("Labour and birth", [("table", [
      ["Stage", "What to check and how often"],
      ["Early first stage", "Contractions and baby's heart rate every hour. Mother's temperature, pulse, blood "
                            "pressure and the opening of the cervix every 4 hours."],
      ["Active first stage (4 cm or more)", "Partograph. Baby's heart rate, contractions, waters, mother's pulse "
                                            "every 30 minutes; cervix every 4 hours."],
      ["Second stage", "Contractions, baby's heart rate, descent and perineum every 5 minutes."],
      ["Third stage", "Active management as ordered by the obstetrician. Check the placenta is complete."],
      ["First hours after birth", "Womb firm, bleeding, pulse, blood pressure every 15 minutes at first, then every "
                                  "30 minutes. Record blood loss."]], [45, 120]),
      "The partograph is a chart of labour. If the line of progress crosses the alert line, the obstetrician is told "
      "at once, or the woman is referred. The action line lies four hours to the right of the alert line."]),
    ("Early warning chart for mothers", [
      "Use a modified early obstetric warning chart for admitted pregnant women and mothers. The adult NEWS2 chart "
      "is not used for them.",
      ("table", [["Sign", "Yellow", "Red"],
        ["Breathing rate a minute", "21–30", "Below 10 or above 30"],
        ["Oxygen saturation (%)", "–", "Below 95"],
        ["Temperature (°C)", "35–36", "Below 35 or above 38"],
        ["Systolic BP (mm Hg)", "90–100 or 150–160", "Below 90 or above 160"],
        ["Diastolic BP (mm Hg)", "90–100", "Above 100"],
        ["Heart rate a minute", "40–50 or 100–120", "Below 40 or above 120"],
        ["Pain score (0 to 3)", "2 or 3", "–"],
        ["Response", "Responds to voice", "Only to pain, or none"]], [65, 50, 50]),
      "One red, or two yellows, means a doctor must assess the woman now."]),
    ("Newborn care at birth", [("steps", [
      "Before every birth, check the newborn corner: warmer on, bag and masks of the right sizes, suction, oxygen. "
      "At least one person trained in newborn resuscitation is present.",
      "Note the time of birth. Receive the baby in warm dry cloth, dry well and remove the wet cloth.",
      "Baby crying or breathing well: put on the mother's chest, skin to skin, covered. Clamp and cut the cord "
      "after 1 to 3 minutes.",
      "Start breastfeeding within the first hour if possible. Then give vitamin K into the thigh muscle: 1 mg, or "
      "0.5 mg if the baby weighs under 1000 g.",
      "Put an identity band on the baby that matches the mother's before either leaves the room."]),
      ("h2", "If the baby is not breathing well"),
      ("steps", [
        "Act within the first minute. Cut the cord, move the baby under the warmer.",
        "Position the head, clear the mouth and nose if needed, dry, rub gently and reposition.",
        "Still not breathing well: start bag and mask ventilation with room air. Give 5 breaths and see that the "
        "chest rises. If not, correct the mask and head position.",
        "Ventilate at 40 to 60 breaths a minute. Check again after 30 seconds of good ventilation.",
        "Still not breathing well: call for help and go on ventilating. If the heart rate is below 60, a person "
        "trained in advanced newborn resuscitation takes over."])]),
    ("After birth, before and at discharge", [("bul", [
      "Check mother and baby within the first 24 hours and again before discharge. Plan a visit within 7 days.",
      "Tell the family to come at once for heavy bleeding, fits, fast or difficult breathing, fever with weakness or "
      "severe abdominal pain.",
      "Give the birth doses of vaccines as in the national schedule."])]),
    ("Care for babies of high-risk pregnancies", [
      "Tell the paediatrician before the expected birth. If we cannot give the level of care the baby may need, "
      "move the mother before birth when it is safe."]),
  ],
  refs=["SBA", "STWANC", "MEOWS", "NSSK", "FBNC", "IMM", "PNDT", "PNDTR", "RBD", "CRSFAQ"],
  map=[("Scope and law", "PC-PNDT Act and Rules; Registration of Births and Deaths Act; Office of the Registrar General (n.d.)"),
       ("Antenatal visits; High-risk pregnancy", "Ministry of Health and Family Welfare (2010); Indian Council of Medical Research (2019)"),
       ("Labour and birth", "Ministry of Health and Family Welfare (2010)"),
       ("Early warning chart for mothers", "Friedman et al. (2018)"),
       ("Newborn care at birth", "Ministry of Health and Family Welfare (2020), (2025)"),
       ("After birth", "Ministry of Health and Family Welfare (2010); National immunization schedule")],
  fill=["Obstetric services we offer", "Referral hospital for high-risk cases", "Obstetrician in charge",
        "Paediatrician on call and how to reach", "Where the PC-PNDT certificate is displayed",
        "Local Registrar of Births and Deaths", "Person who reports births"])

# ---------------------------------------------------------------- COP.8
P8 = dict(n=8, title="Policy on Paediatric and Neonatal Services",
  purpose=["To make sure newborns and children get organised, safe care and are protected from harm.",
           "It applies to all areas of " + H + " where children are seen or admitted."],
  topics=[
    ("Organised and safe care", [
      "The services we offer for newborns and children, and our referral places, are written."]),
    ("Newborn care guidelines", ["Newborn care follows current national guidelines, with set levels of care."]),
    ("Competent staff", ["Staff who care for children have training and competence for that age group."]),
    ("Special provisions", ["Rooms, equipment, medicine doses and consent suit children. A parent or carer can stay."]),
    ("Assessment", ["Every child's assessment includes nutrition, growth, development and immunisation."]),
    ("Protection from abduction and abuse", [
      "Newborns and children are protected from being taken away or harmed. Any suspicion is acted on and reported "
      "as the law requires."]),
  ],
  req=[("COP.8.a", "Commitment*", "Services organised and safe", "2.1"),
       ("COP.8.b", "Commitment*", "Neonatal care by national or international guidelines", "2.2"),
       ("COP.8.c", "Commitment", "Age-specific competence", "2.3"),
       ("COP.8.d", "Commitment", "Special provisions for children", "2.4"),
       ("COP.8.e", "Commitment", "Nutrition, growth, development, immunisation", "2.5"),
       ("COP.8.f", "Commitment*", "Prevention of abduction and abuse", "2.6")],
  refs=["FBNC", "NSSK", "IMM", "MCP", "POCSO", "PINKI", "NABH"])

S8 = dict(file="SOP_COP.8.a_to_f_paediatric_neonatal_services.docx", no="«COP/SOP/08A»",
  short="SOP: Paediatric care", title="Paediatric and Neonatal Services", codes="COP.8.a to COP.8.f",
  purpose="To give the steps for caring for newborns and children and for protecting them. The paediatrician in "
          "charge approves this procedure.",
  sections=[
    ("Scope and referral", [("bul", [
      "Write the ages and conditions we treat, and where we refer the rest.",
      "Stabilise before transfer, send a referral note and use suitable transport (AAC.2)."])]),
    ("Newborn care", [
      "The 2025 national guideline describes levels of newborn care. Decide which level we are.",
      ("table", [["Level", "What it does"],
        ["Newborn care corner", "In every labour room and obstetric theatre: care at birth and resuscitation."],
        ["Newborn stabilisation unit", "Sick and small babies who are not seriously ill; stabilises before referral."],
        ["Special newborn care unit", "Care for sick newborns, except those needing a ventilator or major surgery."],
        ["Neonatal intensive care unit", "Highest level of care."]], [55, 110]),
      "Refer to a special newborn care unit or higher for apnoea, severe breathing difficulty, shock, fits, "
      "temperature below 35.5 °C, weight under 1800 g or over 4 kg, birth before 32 weeks, bleeding, severe jaundice "
      "or a major birth defect. Care at birth is in the obstetric procedure (COP.7)."]),
    ("Staff competence", [("bul", [
      "Keep a list of staff checked as competent for newborns, infants and children.",
      "Newborn care staff are trained in newborn care and resuscitation, for example under Navjaat Shishu Suraksha "
      "Karyakram. Staff for children are trained in paediatric life support (COP.3).",
      "Each shift has at least one competent person, or a written cover arrangement."])]),
    ("Special provisions", [("bul", [
      "Weigh every child. Medicine and fluid doses are worked out by weight and written with the weight.",
      "Keep child sizes of masks, airways, cannulas, cuffs and resuscitation equipment.",
      "Use beds with rails that suit the age, padded sharp edges and floors that do not slip.",
      "A parent or carer may stay with or near the child. They give consent; explain to the child in words they "
      "understand.",
      "Assess, prevent and treat pain."])]),
    ("Assessment", [("table", [["Part", "What to do"],
        ["Nutrition", "Feeding history, weight and length or height. Refer severe undernutrition."],
        ["Growth", "Plot on the growth chart for age and sex, as on the Mother and Child Protection card."],
        ["Development", "Ask about milestones for the age, using the card. Refer delay."],
        ["Immunisation", "Check the card against the national schedule. Give or advise missed doses."]], [40, 125])]),
    ("Early warning score for children", [
      "Use a paediatric early warning score with normal values for each age. The Brighton score is one example. "
      "Add the three parts.",
      ("table", [["Score", "Behaviour", "Circulation", "Breathing"],
        ["0", "Playing, normal", "Pink; refill 1–2 seconds", "Normal, no recession"],
        ["1", "Sleeping", "Pale, or refill 3 seconds", "10 above normal, extra muscles, or oxygen 30% or 4 L/min or more"],
        ["2", "Irritable", "Grey, refill 4 seconds, or heart rate 20 above normal",
         "More than 20 above normal with recession or tracheal tug (pull at the throat), or oxygen 40% or 6 L/min or more"],
        ["3", "Very sleepy, confused, or less response to pain",
         "Grey and mottled, refill 5 seconds or more, heart rate 30 above normal or very slow",
         "5 below normal with recession, tracheal tug or grunting, or oxygen 50% or 8 L/min or more"]], [15, 40, 50, 60]),
      "Add 2 points for nebuliser every 15 minutes or continued vomiting after surgery. The hospital sets the score "
      "at which a doctor is called. Call a doctor for any worry, whatever the score."]),
    ("Preventing abduction", [
      "The Supreme Court has held that a hospital must protect every newborn, and that a hospital's licence should "
      "be suspended if a newborn is trafficked from it, besides other legal action.",
      ("bul", ["Identity bands with the same number on mother and baby. Check them every time the baby is handed back "
               "and at discharge.",
               "Only the parents with the matching band, or staff with a special identity badge, move the baby.",
               "Control entry to labour, postnatal, newborn and children's areas. Use cameras that record all the time.",
               "Discharge a child only to a parent or legal guardian whose identity is checked and recorded.",
               "Tell parents never to hand the baby to an unknown person.",
               "Hold missing baby drills and train staff every year."]),
      ("h2", "If a baby or child is missing"),
      ("steps", ["Raise the alarm. Send staff to every exit. Search every area.",
                 "Inform the police at once, then the administrator.",
                 "Save camera recordings and records. Stay with and support the family."])]),
    ("Abuse", [("bul", [
      "Think of abuse when an injury does not fit the story, care was delayed, or the child says something.",
      "Treat first. Give emergency care without waiting for police papers.",
      "Suspected sexual offence against a child: report to the police or the Special Juvenile Police Unit. This is "
      "a legal duty of every person who knows or suspects it. Failure to report is punishable.",
      "For a girl, a woman doctor examines, in the presence of a parent or person the child trusts; if none, a woman "
      "named by the head of the hospital. Take consent as the law requires.",
      "Keep the child's identity confidential. Treatment is free for victims of sexual offences under the "
      "criminal procedure law.",
      "For other abuse, inform the treating consultant and the police or child protection authority as required."])]),
  ],
  refs=["FBNC", "NSSK", "IMM", "MCP", "PEWS", "WHOCHILD", "NCMEC", "POCSO", "BNSS", "PINKI"],
  map=[("Newborn care; Staff competence", "Ministry of Health and Family Welfare (2020), (2025)"),
       ("Special provisions", "World Health Organization (2018)"),
       ("Assessment", "National immunization schedule; Mother and child protection card (2018)"),
       ("Early warning score for children", "Monaghan (2005)"),
       ("Preventing abduction", "Pinki v. State of Uttar Pradesh (2025); National Center for Missing & Exploited Children (2014)"),
       ("Abuse", "Ministry of Women and Child Development (2013); Bharatiya Nagarik Suraksha Sanhita, 2023, § 397")],
  fill=["Ages and conditions we treat", "Our level of newborn care", "Referral units for newborns and children",
        "Paediatrician in charge", "Early warning score that calls a doctor", "Areas with controlled entry",
        "Name of our missing child alarm", "Police station and child protection contacts"])

# ---------------------------------------------------------------- COP.9
P9 = dict(n=9, title="Policy on Procedural Sedation",
  purpose=["To make sure sedation for procedures is given in one safe way everywhere.",
           "It applies to every area of " + H + " where sedation is given for a test or procedure. General and "
           "regional anaesthesia are covered under COP.10."],
  topics=[
    ("One written way", [
      "Sedation is given only in listed places, to the listed depth, following the sedation procedure."]),
    ("Consent", ["Informed written consent for sedation is taken before any sedative is given."]),
    ("Competent people", [
      "A competent, trained person gives sedation. A second trained person, not doing the procedure, monitors."]),
    ("Monitoring", [
      "Heart rate, cardiac rhythm, breathing rate, blood pressure, oxygen saturation and level of sedation are "
      "monitored and recorded."]),
    ("Recovery and discharge", [
      "The patient is monitored in recovery and leaves only when written objective criteria are met."]),
  ],
  req=[("COP.9.a", "Commitment*", "Sedation given consistently", "2.1"),
       ("COP.9.b", "Commitment", "Informed consent", "2.2"),
       ("COP.9.c", "Commitment", "Competent persons perform and monitor", "2.3"),
       ("COP.9.d", "Commitment", "Minimum monitoring", "2.4"),
       ("COP.9.e", "Commitment", "Monitoring after, and objective discharge", "2.5")],
  refs=["ASA", "ALDRETE", "NABH"])

S9 = dict(file="SOP_COP.9.a_to_e_procedural_sedation.docx", no="«COP/SOP/09A»", short="SOP: Procedural sedation",
  title="Procedural Sedation", codes="COP.9.a to COP.9.e",
  purpose="To give the steps before, during and after sedation. The monitoring steps follow an American "
          "anaesthesiologists' guideline for moderate sedation. The anaesthetist in charge approves this procedure.",
  sections=[
    ("Depth of sedation", [("table", [["Level", "How the patient responds"],
        ["Minimal", "Answers normally."],
        ["Moderate", "Responds purposefully to words, alone or with a light touch. Breathes without help."],
        ["Deep", "Responds purposefully only after repeated or painful stimulation. May need help to keep the airway "
                 "open."]],
        [30, 135]),
      "A patient can slip deeper than planned. The team must be able to rescue from the next deeper level. Pulling "
      "away from pain is not a purposeful response."]),
    ("Before sedation", [("steps", [
      "Check history, medicines, allergy, earlier sedation or anaesthesia problems and the airway. Examine the "
      "patient.",
      "Ask when the patient last ate and drank. Follow the fasting rule. Do not delay urgent sedation for fasting "
      "time alone, but weigh the risk.",
      "Ask an anaesthetist for a very sick patient or a difficult airway.",
      "Explain risks and alternatives and take written consent. For a child, a parent or guardian signs.",
      "Record weight and baseline readings."])]),
    ("People and equipment", [("bul", [
      "The person giving sedation is trained in the medicines used and in airway rescue.",
      "A separate trained person watches the patient all the time. That person may do only small tasks that can be "
      "stopped at once, and only when the patient is stable.",
      "Someone with advanced life support skills is readily available.",
      "In the room: oxygen, suction, bag and mask and airways of the right sizes, intravenous supplies, "
      "defibrillator, resuscitation medicines and the reversal medicines for opioids and benzodiazepines."])]),
    ("Monitoring during sedation", [("table", [["What", "How"],
        ["Level of sedation", "Response to words about every 5 minutes."],
        ["Oxygen saturation", "Pulse oximeter all the time, with alarm."],
        ["Breathing", "Watch all the time. Count the rate. Use capnography (carbon dioxide monitor) unless it cannot "
                      "be used."],
        ["Blood pressure and heart rate", "Before starting, then about every 5 minutes."],
        ["Cardiac rhythm", "ECG monitor for every sedated patient in this hospital."]], [50, 115]),
      "Give oxygen during moderate sedation unless there is a reason not to. Record readings before and after each "
      "medicine, at regular intervals, at the start of recovery and before discharge."]),
    ("If the patient becomes too sleepy", [("steps", [
      "Stop giving sedative. Call for help.",
      "Wake the patient and ask for deep breaths. Open the airway, give oxygen, ventilate if needed.",
      "Give the reversal medicine if the airway or breathing is still not adequate. Do not use it routinely.",
      "Watch longer after a reversal medicine, because sedation can return.",
      "Start CPR if needed (COP.3). Record and report the event."])]),
    ("Recovery and discharge", [
      "Watch in a staffed and equipped area. Check oxygen level continuously while there is risk, and breathing and "
      "circulation every 5 to 15 minutes. Use a written score, for example the modified Aldrete score.",
      ("table", [["Sign", "2 points", "1 point", "0 points"],
        ["Movement", "Four limbs", "Two limbs", "None"],
        ["Breathing", "Deep breath and cough", "Short of breath or shallow", "Not breathing"],
        ["Blood pressure vs before", "Within 20%", "20 to 49% different", "50% or more different"],
        ["Consciousness", "Fully awake", "Wakes on calling", "No response"],
        ["Oxygen saturation", "Above 92% on room air", "Needs oxygen to stay above 90%", "Below 90% with oxygen"]],
        [40, 42, 42, 41]),
      "The patient leaves recovery with a score of 9 or 10 and back near the usual level of consciousness. For a "
      "patient who could not move all limbs or respond fully before, compare with that baseline. A day-care patient "
      "goes home with a responsible adult, with written advice on food, medicines, activity and an emergency phone "
      "number."]),
  ],
  refs=["ASA", "ALDRETE"],
  map=[("Depth of sedation; Before sedation", "American Society of Anesthesiologists Task Force (2018)"),
       ("People and equipment; Monitoring", "American Society of Anesthesiologists Task Force (2018)"),
       ("If the patient becomes too sleepy", "American Society of Anesthesiologists Task Force (2018)"),
       ("Recovery and discharge", "American Society of Anesthesiologists Task Force (2018); Aldrete (1995)")],
  fill=["Places where sedation is given and the depth allowed in each", "Sedation medicines used",
        "Fasting rule (hours for food and for clear fluids)", "Persons allowed to give sedation",
        "Persons allowed to monitor", "Who may give deep sedation", "Anaesthetist in charge", "Emergency phone number for day-care patients"])
