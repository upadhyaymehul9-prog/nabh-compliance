# -*- coding: utf-8 -*-
"""MOM.4 policy and SOP. Content rules: SHCO_WRITING_RULES.md (no source, no line)."""
H = "«Hospital Name»"

P4 = dict(n=4, title="Policy on Uniform Writing of Medication Orders",
  purpose=[
    "To make sure that every medication order in " + H + " is written by a person allowed to write it, in the same "
    "place every time, in a form that can be read, and with the details a nurse and a pharmacist need.",
    "It applies to every doctor who writes orders, the nurses and pharmacists who read them, the medicine committee and the "
    "management.",
    "Where a line follows a rule of law, the rule is named in the text. Lines taken from the Ministry's Hospital "
    "Manual or from another named source say so. All other lines are good practice and are marked so."],
  topics=[
    ("Who may write medication orders", [
      "Only a doctor who holds a qualification recognised by the Medical Council of India and is registered with "
      "the Council or a State Medical Council may practise modern medicine (Indian Medical Council regulations, "
      "2002, regulation 1.1.3).",
      "The hospital keeps a written list of the people who may write medication orders, with the registration "
      "number of each (good practice). The medicine committee or the management approves the list.",
      "The list is kept up to date when a person joins, leaves or changes role. The nurse and the pharmacist "
      "can see it (good practice).",
      "The hospital writes who keeps the list on the page \"Fill once before use\"."]),
    ("One place and one patient", [
      "Medication orders are written in the one section of the case sheet that the hospital has fixed. The "
      "Hospital Manual asks that orders are written legibly in the defined section of the case sheet.",
      "Every page that carries an order shows the patient's name and the patient's unique ID (good practice). WHO "
      "asks health workers to use at least two identifiers for a patient before care is given.",
      "An order written in any other place is not acted on. It is sent back to the doctor (good practice).",
      "If the hospital uses an electronic record, the order is entered in the screen the hospital has fixed "
      "for orders (good practice)."]),
    ("Legible, dated, timed and signed", [
      "The Hospital Manual says that a prescription is signed, carries the doctor's name, is timed and dated, and "
      "has the doctor's stamp. It says that entries in the case sheet are signed, named, dated and timed.",
      "Every doctor shows the registration number on all prescriptions (Indian Medical Council regulations, "
      "2002, regulation 1.4.1).",
      "NCC MERP recommends that a prescription is legible and that abbreviations are avoided.",
      "For a prescription that leads to a sale of a Schedule H, H1 or X drug, the Drugs Rules, 1945 (rule 65(10)) "
      "ask that it is in writing, signed with the usual signature and dated.",
      "An order that cannot be read is not acted on. The nurse or the pharmacist goes back to the doctor "
      "(good practice). The pharmacist does not guess (see policy MOM.3)."]),
    ("What an order must say", [
      "Every order carries the name of the medicine, the route, the strength and how often, or the time, it is "
      "to be given. These are the details the NABH standard asks for.",
      "The Pharmacy Practice Regulations ask the pharmacist to check, among other things, the dosage form, the "
      "route and the length of treatment (regulation 9.1(f)).",
      "NCC MERP recommends that a zero is not written after a decimal point and that a short note says what the "
      "medicine is for.",
      "The hospital keeps its own list of abbreviations that are not to be used in orders (good practice). The "
      "list is on the page \"Fill once before use\".",
      "Spoken orders follow policy MOM.3."]),
    ("Orders that do not meet these rules", [
      "A nurse or pharmacist who finds an order that is in the wrong place, cannot be read, is unsigned, or "
      "misses a detail, sends it back to the doctor before the medicine is given or dispensed (good practice). "
      "The Pharmacy Practice Regulations ask the pharmacist to check the prescription before dispensing "
      "(regulation 9.1(a) and (b)).",
      "Each return is written in a log, with what was wrong and when it was put right (good practice).",
      "If the medicine is needed at once and the patient is in danger, the nurse calls the doctor and takes "
      "a spoken order as in policy MOM.3 (good practice)."]),
    ("Checking and putting right", [
      "The hospital checks orders from time to time. The Hospital Manual asks for regular checks that case "
      "records are complete (section 12.06).",
      "The check looks at the points in this policy: who wrote the order, where it is written, the name and ID, "
      "legibility, date, time, signature and the details of the order (good practice).",
      "The hospital writes who checks, how often and how many orders on the page \"Fill once before use\".",
      "The result goes to the medicine committee. The Hospital Manual asks the quality officer to report deviations to "
      "the Quality and Safety Committee (section 18.08). Each action has a name, a date and a status and is "
      "followed until it is closed (good practice)."]),
  ],
  req=[("MOM.4.a", "Commitment*", "Only authorised people write medication orders", "2.1"),
       ("MOM.4.b", "Commitment", "Orders are in one place and carry the patient's name and unique ID", "2.2"),
       ("MOM.4.c", "Commitment", "Orders can be read and carry date, time and signature", "2.3"),
       ("MOM.4.d", "Commitment", "Orders carry medicine name, route, strength and how often or when", "2.4")],
  refs=["NABH", "NMC113", "DRSUB", "PCIREG4", "DGHSM4", "WHOS2", "NCCWRITE"])


S4 = dict(file="SOP_MOM.4.a_to_d_uniform_medication_orders.docx", no="«MOM/SOP/04»",
  short="SOP: Uniform Medication Orders",
  title="Uniform Medication Orders", codes="MOM.4.a to MOM.4.d",
  purpose="This procedure explains who may write a medication order, where it is written, how it is checked "
          "before the medicine is given or dispensed, and what is done when an order does not meet the rules.",
  sections=[
    ("Who does what", [("table", [
      ["Role", "What this person does under this SOP"],
      ["Prescriber (doctor)", "Writes orders in the fixed place, legibly, with name, ID, date, time, signature and "
                              "registration number."],
      ["Nurse", "Checks each order before giving the medicine and sends back one that does not meet the rules."],
      ["Pharmacist", "Checks each order before dispensing and sends back one that does not meet the rules."],
      ["Person who keeps the list of prescribers (named by the hospital)", "Keeps the list up to date."],
      ["Person who audits (named by the hospital)", "Checks a sample of orders and writes the report."],
      ["Committee", "Reads the report and decides the action."]],
      [45, 120])]),
    ("Keeping the list of people who may write orders", [("steps", [
      "The hospital keeps a written list of the people who may write medication orders. For each person write the "
      "name, the role, the registration number and the date from which the person may write orders.",
      "Only a doctor with a recognised qualification and a valid registration may practise modern medicine "
      "(Indian Medical Council regulations, 2002, regulation 1.1.3). Look at the registration before adding "
      "anyone.",
      "Update the list when a person joins, leaves or changes role. Write it in Record 01.",
      "Keep the list where the nurse and the pharmacist can see it."])]),
    ("Writing an order", [("steps", [
      "Write the order in the section of the case sheet that the hospital has fixed (Hospital Manual, section "
      "3.09). Do not write it anywhere else.",
      "Write the patient's name and unique ID on every page that carries an order.",
      "Write so that it can be read. Do not use abbreviations from the hospital's list of those not to be used. Do "
      "not write a zero after a decimal point (NCC MERP).",
      "Write: the name of the medicine; the route; the strength; how often, or the time it is to be given. Add a "
      "short note of what the medicine is for.",
      "Write the date and the time. Sign, print your name and put your stamp (Hospital Manual, sections 2.51 to "
      "2.53 and 3.10). Write your registration number on a prescription (Indian Medical Council regulations, "
      "2002, regulation 1.4.1).",
      "For a spoken order, follow SOP MOM.3."])]),
    ("Checking an order before you act", [("steps", [
      "Before a nurse gives, or a pharmacist dispenses, a medicine, look at the order.",
      "Check that: it is written by a person on the list; it is in the fixed place; the name and unique ID are "
      "those of the patient in front of you; it can be read; it has the date, time and signature; and it has "
      "the name of the medicine, route, strength and how often or when.",
      "If all points are met, go ahead.",
      "If any point is not met, do not give or dispense the medicine. Go to the next section.",
      "The pharmacist also checks the dosage form and the length of treatment (Pharmacy Practice Regulations, "
      "regulation 9.1(f))."])]),
    ("When an order does not meet the rules", [("steps", [
      "Tell the doctor at once and send the order back. Say what is wrong.",
      "Write it in the right log: Record 02 for an order in the wrong place, Record 03 for an order that cannot be "
      "read or is not signed, dated or timed, and Record 04 for an order that misses the medicine, route, "
      "strength or how often.",
      "The doctor puts it right. Write the time it was put right.",
      "If the medicine is needed at once and the patient is in danger, call the doctor and take a spoken order "
      "(SOP MOM.3).",
      "If the same order is stopped again and again, write it in Record 05 and tell the medicine committee."]),
      "Note: the hospital decides who may stop an order and what is said to the patient and family when a dose "
      "is late because an order was sent back."]),
    ("Checking orders and putting problems right", [("steps", [
      "The person named by the hospital takes a sample of orders as often as the hospital decides, from "
      "in-patients, out-patients and the emergency area (Hospital Manual, section 12.06 asks for regular checks "
      "of case records).",
      "Check each order for the points in this SOP. Count how many met each point.",
      "Write the result in a report and send it to the medicine committee.",
      "The medicine committee reads the report and decides the action, for example teaching, a change to the case sheet, "
      "or feedback to one doctor.",
      "Write each action with a name, a date and a status. Follow it until it is closed."])]),
  ],
  refs=["NMC113", "DRSUB", "PCIREG4", "DGHSM4", "WHOS2", "NCCWRITE"],
  map=[["Who does what", "NABH (2022)"],
       ["Keeping the list of people who may write orders", "Medical Council of India (2002)"],
       ["Writing an order", "Directorate General of Health Services (2025); Medical Council of India (2002); NCC "
                            "MERP (2015)"],
       ["Checking an order before you act", "WHO (2007); Pharmacy Council of India (2015); The Drugs Rules, 1945"],
       ["When an order does not meet the rules", "Pharmacy Council of India (2015)"],
       ["Checking orders and putting problems right", "Directorate General of Health Services (2025)"]],
  fill=["Hospital name",
        "Who keeps the list of people who may write medication orders, and who approves it",
        "The fixed place for orders in the case sheet and in the electronic record, if one is used",
        "The hospital's list of abbreviations that are not to be used in orders",
        "Who may stop an order, and what is said to the patient and family when a dose is late",
        "Who checks orders, how often, and how many orders in each check"])
