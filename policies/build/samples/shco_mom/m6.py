# -*- coding: utf-8 -*-
"""MOM.6 policy and SOP (administration). Content rules: SHCO_WRITING_RULES.md (no source, no line)."""
H = "«Hospital Name»"

P6 = dict(n=6, title="Policy on Safe Administration of Medications",
  purpose=[
    "To make sure that every medicine in " + H + " is given safely: to the right patient, from the order, with "
    "the strength, route and time checked, with care that no tube or line is wrongly connected, and with every "
    "dose written down.",
    "It applies to every nurse and doctor who gives medicines, the pharmacist, the medicine committee and the management.",
    "Where a line follows a rule of law, the rule is named in the text. Lines taken from the Ministry's Hospital "
    "Manual, from WHO or from another named source say so. All other lines are good practice and are marked so."],
  topics=[
    ("Giving medicines safely", [
      "NCC MERP counts as a medication error any avoidable event that can lead to wrong use of a medicine, or to "
      "harm to a patient, at a time when a health worker, the patient or a consumer is in charge of the "
      "medicine.",
      "The Hospital Manual asks that injections are given with safe injection practice, and that high-risk and "
      "narcotic drugs are given under medical supervision.",
      "The hospital names who may give medicines, and which medicines only a doctor gives (good practice). The "
      "names are on the page \"Fill once before use\".",
      "A medicine is given only against a written order that meets policy MOM.4 (good practice)."]),
    ("Labelling a prepared medicine", [
      "A medicine that is drawn up or mixed is labelled before the next medicine is prepared (good practice). "
      "The label carries the patient's name and ID, the name and strength of the medicine and the time it was "
      "prepared (good practice).",
      "One medicine is prepared at a time for one patient (good practice).",
      "A medicine that cannot be identified from its label is not given. It is discarded (good practice)."]),
    ("Knowing the patient", [
      "The Hospital Manual asks that each patient wears an identity band with name, gender, age and the unique "
      "hospital ID.",
      "WHO asks health workers to check the identity of the patient and to match the right patient with the right "
      "care before it is given. WHO encourages the use of at least two identifiers.",
      "Before each dose, the person giving it checks the identity band and asks the patient, or the family if the "
      "patient cannot answer, to say the name (good practice).",
      "The room number or the bed number is not used as an identifier (good practice). WHO notes that missing "
      "bands or wrong information limit the use of wristbands."]),
    ("Checking the order and the medicine", [
      "The person giving the medicine reads the order, not a copy or a memory of it (good practice).",
      "The person looks at the medicine itself and checks it against the order: the name, the label, the "
      "expiry date and the look of the medicine (good practice).",
      "If the medicine does not match, or looks wrong, it is not given. The person asks the pharmacist (good "
      "practice).",
      "The strength, the route and the time are checked against the order before every dose (good practice). If "
      "anything does not match, the dose is not given until the doctor has been asked.",
      "WHO asks that concentrated electrolyte solutions are controlled (Patient Safety Solution 5). The hospital "
      "writes on the page \"Fill once before use\" how it controls them."]),
    ("Tubes, lines and connectors", [
      "WHO describes how a wrong connection between tubes and catheters can send a medicine by the wrong route, "
      "and how serious the harm can be (Patient Safety Solution 7).",
      "As WHO suggests, the person giving a medicine traces the line from the patient to the point of connection "
      "before connecting or giving anything.",
      "As WHO suggests, high-risk catheters, such as arterial, epidural and intrathecal catheters, are labelled.",
      "WHO suggests that a syringe with a standard Luer connector is not used for oral medicines or enteral "
      "feeds.",
      "WHO suggests that lines are checked again when the patient moves to a new place and at each change of "
      "shift. The hospital adds this to its hand-over.",
      "When new equipment is bought, the hospital looks at whether it can be wrongly connected, as WHO suggests.",
      "Staff never change a connector to make it fit. Help is asked from the clinical staff (WHO)."]),
    ("Writing down every dose", [
      "The Hospital Manual asks that entries in the case sheet are signed, named, dated and timed.",
      "The person who gives a dose writes it down straight away: the medicine, the dose, the route, the date, "
      "the time, and the name and signature of the person who gave it (good practice).",
      "A dose that is not given is also written down with the reason (good practice).",
      "The hospital checks from time to time that the records are complete (Hospital Manual, section 12.06)."]),
    ("A patient who takes his or her own medicine", [
      "The hospital decides whether a patient may take his or her own medicine in the hospital. The sources "
      "used for this document do not set a rule, so the hospital sets its own (good practice).",
      "A patient does so only if the doctor has written an order that allows it, the pharmacist has checked the "
      "medicine, and a nurse has checked that the patient knows how to take it (good practice).",
      "The nurse sees the dose taken and writes it down (good practice).",
      "The doctor may stop self-administration at any time. The patient is told (good practice)."]),
    ("Medicines brought from outside", [
      "The hospital decides whether medicines brought in by a patient or family may be used. The sources used "
      "for this document do not set a rule, so the hospital sets its own (good practice).",
      "A medicine from outside is shown to the pharmacist. The pharmacist checks the name, the strength, the "
      "expiry date and the pack (good practice).",
      "The doctor writes an order that allows the medicine. Without the order, it is not given (good practice).",
      "The nurse writes the medicine in the record and keeps it as the pharmacist advises (good practice)."]),
  ],
  req=[("MOM.6.a", "Commitment*", "Medications are administered safely", "2.1"),
       ("MOM.6.b", "Commitment", "A prepared medication is labelled before the next is prepared", "2.2"),
       ("MOM.6.c", "Commitment", "The patient is identified before administration", "2.3"),
       ("MOM.6.d", "CORE", "The medication is checked against the order and looked at", "2.4"),
       ("MOM.6.e", "Commitment", "Strength, route and timing are checked against the order", "2.4"),
       ("MOM.6.f", "CORE*", "Measures prevent wrong connection of catheters and tubing", "2.5"),
       ("MOM.6.g", "Commitment", "Administration is documented", "2.6"),
       ("MOM.6.h", "Commitment*", "Self-administration is governed", "2.7"),
       ("MOM.6.i", "Achievement*", "Medications brought from outside are governed", "2.8")],
  refs=["NABH", "NCCDEF", "DGHSM6", "WHOS2", "WHOS5", "WHOS7"])


S6 = dict(file="SOP_MOM.6.a_to_i_safe_administration.docx", no="«MOM/SOP/06»",
  short="SOP: Safe Administration",
  title="Safe Administration", codes="MOM.6.a to MOM.6.i",
  purpose="This procedure explains how a nurse or doctor gives a medicine safely: how a prepared medicine is "
          "labelled, how the patient is identified, how the order and the medicine are checked, how tubes and "
          "lines are checked, how the dose is written down, and how self-administration and medicines from outside "
          "are handled.",
  sections=[
    ("Who does what", [("table", [
      ["Role", "What this person does under this SOP"],
      ["Nurse or doctor who gives the medicine", "Follows the steps below before every dose and writes the "
                                                 "dose down."],
      ["Treating doctor", "Writes the order, and the order for self-administration or for a medicine from outside."],
      ["Pharmacist", "Checks a medicine from outside or one that looks wrong, and helps with questions."],
      ["Person who audits (named by the hospital)", "Watches a sample of doses and checks the records."],
      ["Committee", "Reads the report and decides the action."]],
      [45, 120])]),
    ("Before every dose", [("steps", [
      "Use safe injection practice for injections (Hospital Manual, section 3.25).",
      "Read the order itself. Check that it meets SOP MOM.4.",
      "Identify the patient as in the next section.",
      "Look at the medicine. Check the name, the label, the expiry date and the look of it against the order.",
      "Check the strength, the route and the time against the order.",
      "Give high-risk and narcotic drugs under medical supervision (Hospital Manual, section 3.25).",
      "If anything does not match, do not give the dose. Ask the pharmacist or the doctor.",
      "Write the dose down as in the section on writing."])]),
    ("Preparing a medicine", [("steps", [
      "Prepare one medicine at a time for one patient.",
      "Label the prepared medicine at once, before you prepare the next. The label carries the patient's name and "
      "ID, the name and strength of the medicine, and the time it was prepared.",
      "Do not give a medicine that cannot be identified from its label. Discard it.",
      "Write any spot check in Record 02."])]),
    ("Identifying the patient", [("steps", [
      "Check the identity band for the name and the unique ID (Hospital Manual, section 3.04).",
      "Ask the patient to say his or her name. If the patient cannot answer, ask the family.",
      "Use at least two identifiers (WHO, 2007). Do not use the bed number or the room number as an identifier.",
      "Match the name and ID with the order and the medicine.",
      "If the band is missing or the information is wrong, do not give the dose until the identity is confirmed "
      "and a new band is put on.",
      "Write a spot check in Record 03."])]),
    ("Checking the order and the medicine", [("steps", [
      "If the medicine does not match the order, or looks wrong, set it aside and ask the pharmacist. Write it in "
      "Record 04.",
      "If the strength, route or time does not match the order, do not give the dose. Ask the doctor. Write it in "
      "Record 05.",
      "Keep concentrated electrolyte solutions as the hospital has decided (WHO, 2007)."]),
      "Note: the hospital writes on the page \"Fill once before use\" how concentrated electrolyte solutions "
      "are controlled."]),
    ("Tubes, lines and connectors", [("steps", [
      "Before connecting a medicine, trace each line from the patient to the point of connection (WHO, 2007).",
      "Check that the line and the route match the order.",
      "Do not use a syringe with a standard Luer connector for an oral medicine or an enteral feed (WHO, 2007).",
      "Label the arterial, epidural and intrathecal catheters (WHO, 2007).",
      "Never change a connector to make it fit. Ask the clinical staff for help (WHO, 2007).",
      "At each change of shift, and when the patient moves to another place, trace and check all the lines again "
      "and say so at the hand-over.",
      "Write a spot check in Record 06."])]),
    ("Writing down the dose", [("steps", [
      "Write down at once: the medicine, the dose, the route, the date, the time, and your name and signature "
      "(Hospital Manual, section 3.10).",
      "If a dose is not given, write that it was not given and why.",
      "The person who audits checks a sample of the records for completeness and timing. Write the result in "
      "Record 07.",
      "If a dose is wrong, late or missed, see policy MOM.7."])]),
    ("A patient who takes his or her own medicine", [("steps", [
      "Allow this only if the doctor has written an order that allows it.",
      "The pharmacist checks the medicine. A nurse checks that the patient knows the dose, the time and how to "
      "take it.",
      "The nurse sees the dose taken and writes it down.",
      "Write the order, the checks and the date in Record 08.",
      "The doctor may stop the arrangement at any time. Tell the patient and write it in Record 08."]),
      "Note: the hospital's rule on self-administration is on the page \"Fill once before use\"."]),
    ("Medicines brought from outside", [("steps", [
      "Take the medicine to the pharmacist. The pharmacist checks the name, the strength, the expiry date and the "
      "pack.",
      "The doctor writes an order that allows the medicine. If there is no order, do not give it.",
      "Write the check and the order in Record 09.",
      "Store the medicine as the pharmacist advises. Return it to the family when the patient goes home, or "
      "discard it as the hospital decides.",
      "If you cannot give a dose, or hold it back for any reason, write it in Record 10."])]),
  ],
  refs=["NCCDEF", "DGHSM6", "WHOS2", "WHOS5", "WHOS7"],
  map=[["Who does what", "NABH (2022)"],
       ["Before every dose", "Directorate General of Health Services (2025)"],
       ["Preparing a medicine", "The hospital's own rule (good practice)"],
       ["Identifying the patient", "Directorate General of Health Services (2025); WHO (2007)"],
       ["Checking the order and the medicine", "WHO (2007); the hospital's own rule (good practice)"],
       ["Tubes, lines and connectors", "WHO (2007)"],
       ["Writing down the dose", "Directorate General of Health Services (2025)"],
       ["A patient who takes his or her own medicine", "The hospital's own rule (good practice)"],
       ["Medicines brought from outside", "The hospital's own rule (good practice)"]],
  fill=["Hospital name",
        "Who may give medicines, and which medicines only a doctor gives",
        "How concentrated electrolyte solutions are controlled",
        "The hospital's rule on a patient taking his or her own medicine",
        "The hospital's rule on medicines brought from outside",
        "Who watches a sample of doses and checks records, how often, and how many in each check"])
