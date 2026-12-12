# -*- coding: utf-8 -*-
"""MOM.5 policy and SOP (dispensing). Content rules: SHCO_WRITING_RULES.md (no source, no line)."""
H = "«Hospital Name»"

P5 = dict(n=5, title="Policy on Safe Dispensing of Medications",
  purpose=[
    "To make sure that medicines in " + H + " are dispensed safely: the right medicine reaches the right patient, "
    "recalled and near-expiry stock is dealt with, every dispensed medicine is labelled, high-risk orders are "
    "checked before dispensing, and returned medicines are handled with care.",
    "It applies to the pharmacist and pharmacy staff, the nurses who collect or return medicines, the medicine committee "
    "and the management.",
    "Where a line follows a rule of law, the rule is named in the text. Lines taken from the Ministry's Hospital "
    "Manual or from another named source say so. All other lines are good practice and are marked so."],
  topics=[
    ("Dispensing safely", [
      "Before a medicine is handed over, the pharmacist checks that it matches the prescription, that it has not "
      "expired, that it is labelled, that the accuracy has been checked, and that the dispensing is written down "
      "(Pharmacy Practice Regulations, 2015, regulation 9.1(g)).",
      "For Schedule H, Schedule H1 and Schedule X drugs, the Drugs Rules, 1945 (rule 65(11) and (11A)) do not "
      "allow the pharmacist to change the medicine named in the prescription.",
      "The Hospital Manual asks the pharmacy to reconcile stock each day and to issue stock that expires first "
      "(first in, first out). It says that loose tablets are not dispensed, and that the pharmacy keeps lists of "
      "look-alike and sound-alike medicines and of high-risk medicines.",
      "Only the people the hospital names dispense medicines (good practice). The hospital writes the names on "
      "the page \"Fill once before use\"."]),
    ("Recalled medicines", [
      "The Central Drugs Standard Control Organization has issued Guidelines on Recall and Rapid Alert System for "
      "Drugs, effective 18 July 2024. They apply to licensees, including retailers. The guidelines define a "
      "recall and set levels of recall; the retail level includes hospital pharmacies. They give a step-by-step "
      "procedure.",
      "The pharmacy follows those guidelines when a recall notice reaches it (see the SOP).",
      "The hospital gives one person the job of receiving recall notices and acting on them (good practice).",
      "Recalled stock is set apart, away from stock that can be issued, and is not dispensed (good practice).",
      "Each recall, with what was done, is written in a register (good practice)."]),
    ("Medicines near their expiry date", [
      "The Hospital Manual asks that short-dated and expired drugs are reported to the pharmacy medical officer "
      "in charge, and that a list of stock and expiry dates is made every quarter.",
      "The Hospital Manual asks that near-expiry stock in the wards is kept apart from other stock.",
      "The hospital writes how many months before expiry a medicine counts as near expiry on the page \"Fill once "
      "before use\".",
      "The pharmacist reviews near-expiry stock at the interval the hospital fixes and the action is "
      "written down: use first, return to the supplier, or discard (good practice)."]),
    ("Labelling dispensed medicines", [
      "The pharmacist checks that a dispensed medicine is labelled (Pharmacy Practice Regulations, "
      "regulation 9.1(g)). The Hospital Manual asks that medicines kept in a ward carry the name of the "
      "medicine and the expiry date.",
      "The hospital fixes the details a label must carry. The list is in the SOP and is good practice.",
      "A medicine without a label is not given to the patient or the ward. The pharmacist labels it or "
      "does not dispense it (good practice)."]),
    ("High-risk orders", [
      "The hospital keeps a list of its high-risk medicines and of its look-alike and sound-alike medicines, "
      "as the Hospital Manual asks.",
      "WHO describes the situations in which medicines are most likely to cause harm (Medication safety in "
      "high-risk situations, 2019). WHO also lists suggested actions for look-alike, sound-alike medicine names "
      "(Patient Safety Solution 1).",
      "An order for a high-risk medicine is checked by a second trained person before it is dispensed (good "
      "practice). The two people sign.",
      "The hospital writes on the page \"Fill once before use\" which medicines are in its high-risk list."]),
    ("Medicines returned to the pharmacy", [
      "The Hospital Manual does not set rules for medicines returned to the pharmacy. The hospital therefore sets "
      "its own rule (good practice).",
      "A returned medicine is not put back into stock unless the pharmacist is sure it is in its original sealed "
      "pack, is within its expiry date and has been kept as the label says (good practice).",
      "Each return is written in a register, with what happened to the medicine: put back, returned to the "
      "supplier or discarded (good practice).",
      "The hospital writes on the page \"Fill once before use\" who decides whether a returned medicine may be "
      "reused."]),
    ("Checking and putting right", [
      "The hospital checks its dispensing from time to time, and the quality officer reports deviations to the "
      "Quality and Safety Committee (Hospital Manual, section 18.08).",
      "The check looks at dispensing against the prescription, labels, recalls, near-expiry stock, high-risk "
      "checks and returns (good practice).",
      "The result goes to the medicine committee. Each action has a name, a date and a status and is followed until it is "
      "closed (good practice).",
      "The pharmacist stops dispensing a medicine if the final check cannot be done, and tells the prescriber (good "
      "practice)."]),
  ],
  req=[("MOM.5.a", "Commitment*", "Medications are dispensed safely", "2.1"),
       ("MOM.5.b", "Commitment*", "Recalled medications are handled", "2.2"),
       ("MOM.5.c", "Commitment*", "Medications near their expiry date are handled", "2.3"),
       ("MOM.5.d", "CORE*", "Dispensed medications are labelled", "2.4"),
       ("MOM.5.e", "CORE", "High-risk orders are checked before dispensing", "2.5"),
       ("MOM.5.f", "Commitment*", "Medications returned to the pharmacy are handled", "2.6")],
  refs=["NABH", "PCIREG4", "DRSUB", "DGHSM5", "CDSCOREC", "WHOHR", "WHOLASA"])


S5 = dict(file="SOP_MOM.5.a_to_f_safe_dispensing.docx", no="«MOM/SOP/05»",
  short="SOP: Safe Dispensing",
  title="Safe Dispensing", codes="MOM.5.a to MOM.5.f",
  purpose="This procedure explains how medicines are dispensed with a final check, how a recall is handled, how "
          "near-expiry stock is handled, how a dispensed medicine is labelled, how a high-risk order is checked, "
          "and how a medicine returned to the pharmacy is handled.",
  sections=[
    ("Who does what", [("table", [
      ["Role", "What this person does under this SOP"],
      ["Pharmacist", "Checks and dispenses, labels, checks recall notices and near-expiry stock, and decides on "
                     "returned medicines."],
      ["Second checker (a trained person named by the hospital)", "Checks a high-risk order before it is "
                                                                  "dispensed."],
      ["Person who receives recall notices (named by the hospital)", "Receives each notice and starts the "
                                                                     "recall steps."],
      ["Nurse", "Collects medicines for the ward, checks the label, and returns medicines that are not used."],
      ["Committee", "Reads the report and decides the action."]],
      [45, 120])]),
    ("Dispensing with a final check", [("steps", [
      "Take the order that has been checked under SOP MOM.4.",
      "Pick the medicine. Check the name, strength and dosage form against the prescription. Do not dispense a "
      "different medicine for a Schedule H, H1 or X drug (Drugs Rules, 1945, rule 65(11) and (11A)).",
      "Check the expiry date. Do not dispense an expired medicine.",
      "Label the medicine as in the section below.",
      "Do a final check of the medicine, the label and the quantity against the prescription. Write the check in "
      "Record 01 (Pharmacy Practice Regulations, regulation 9.1(g)).",
      "Do not dispense loose tablets (Hospital Manual, section 2.46). Issue stock that expires first (section 2.44).",
      "If the final check cannot be done, do not dispense. Tell the prescriber and write it in Record 07."])]),
    ("Handling a recall", [("steps", [
      "When a recall notice reaches the pharmacy, the named person writes it in Record 02 with the date and the "
      "medicine, batch and manufacturer.",
      "Follow the step-by-step procedure in the Guidelines on Recall and Rapid Alert System for Drugs (CDSCO, "
      "2024).",
      "Find all stock of the batch in the pharmacy, in the wards, and in the emergency and procedure-room kits.",
      "Set the stock apart, label it \"recalled, do not use\", and stop dispensing it.",
      "Tell the doctors and nurses. Find out whether any patient has received the batch and tell the treating "
      "doctor.",
      "Return or discard the stock as the notice says. Write what was done and the date in Record 02."]),
      "Note: the hospital decides who tells patients, and how. Ask a lawyer how the recall rules apply to your "
      "hospital pharmacy."]),
    ("Handling medicines near their expiry date", [("steps", [
      "At the interval the hospital fixes, check the pharmacy, the ward stock and the emergency and procedure-room "
      "kits for medicines near expiry. Use the "
      "number of months on the page \"Fill once before use\".",
      "Keep near-expiry ward stock apart from other stock (Hospital Manual, section 3.47).",
      "Report short-dated and expired drugs to the pharmacy medical officer in charge (Hospital Manual, section "
      "2.49).",
      "Decide the action: use first, return to the supplier, or discard. Write it in Record 03.",
      "Make a list of stock and expiry dates every quarter (Hospital Manual, section 2.50)."])]),
    ("Labelling a dispensed medicine", [("steps", [
      "Put a label on every dispensed medicine (Pharmacy Practice Regulations, regulation 9.1(g)).",
      "The hospital's label carries: the patient's name and ID; the name of the medicine; the strength; the dose, "
      "route and how often; the date dispensed; the expiry date; and how it is to be kept. These items are good "
      "practice; the hospital may add to them.",
      "A medicine kept in the ward carries the name of the medicine and the expiry date (Hospital Manual, section "
      "3.47).",
      "Check the label against the prescription before the medicine leaves the pharmacy.",
      "Check a sample of labels as the hospital decides. Write the result in Record 04."])]),
    ("Checking a high-risk order", [("steps", [
      "Use the hospital's list of high-risk medicines and the list of look-alike and sound-alike medicines "
      "(Hospital Manual, sections 2.47 and 2.48).",
      "For an order on the list, a second trained person checks the order, the medicine picked, the dose and "
      "the patient before it is dispensed. This is good practice.",
      "Both people sign in Record 05.",
      "If the two do not agree, do not dispense. Go back to the prescriber."])]),
    ("Medicines returned to the pharmacy", [("steps", [
      "The nurse returns the medicine with a note of the patient, the ward and the reason.",
      "The pharmacist looks at the medicine. Put it back in stock only if it is in its original sealed pack, is "
      "within its expiry date and has been kept as the label says. This rule is good practice.",
      "Otherwise return it to the supplier or discard it as the hospital decides.",
      "Write each return and what happened to the medicine in Record 06."])]),
    ("Checking and putting problems right", [("steps", [
      "The person named by the hospital checks a sample of dispensing as often as the hospital decides.",
      "Check against the prescription, the label, recalls, near-expiry stock, high-risk checks and returns.",
      "Write the result in a report. The quality officer reports deviations to the Quality and Safety "
      "Committee (Hospital Manual, section 18.08).",
      "The medicine committee decides the action. Write each action with a name, a date and a status. Follow it until it is "
      "closed."])]),
  ],
  refs=["PCIREG4", "DRSUB", "DGHSM5", "CDSCOREC", "WHOHR", "WHOLASA"],
  map=[["Who does what", "NABH (2022)"],
       ["Dispensing with a final check", "Pharmacy Council of India (2015); The Drugs Rules, 1945; Directorate "
                                         "General of Health Services (2025)"],
       ["Handling a recall", "Central Drugs Standard Control Organization (2024)"],
       ["Handling medicines near their expiry date", "Directorate General of Health Services (2025)"],
       ["Labelling a dispensed medicine", "Pharmacy Council of India (2015); Directorate General of Health "
                                         "Services (2025)"],
       ["Checking a high-risk order", "Directorate General of Health Services (2025); WHO (2019); WHO (2007)"],
       ["Medicines returned to the pharmacy", "The hospital's own rule (good practice)"],
       ["Checking and putting problems right", "Directorate General of Health Services (2025)"]],
  fill=["Hospital name",
        "The people who may dispense medicines",
        "The person who receives recall notices and starts the recall steps",
        "How many months before expiry a medicine counts as near expiry, and how often near-expiry stock is "
        "checked",
        "The hospital's list of high-risk and look-alike, sound-alike medicines",
        "Who decides whether a returned medicine may be reused",
        "Who checks dispensing, how often, and how many items in each check"])
