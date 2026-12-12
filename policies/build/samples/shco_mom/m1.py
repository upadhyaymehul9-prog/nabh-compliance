# -*- coding: utf-8 -*-
"""MOM.1 policy and SOP. Content rules: SHCO_WRITING_RULES.md (no source, no line)."""
H = "«Hospital Name»"

P1 = dict(n=1, title="Policy on Committee Oversight of Pharmacy and Medicine Management",
  purpose=[
    "To make sure that the medicines used in " + H + " are chosen, bought, kept and prescribed under the guidance of "
    "a committee, and not by one person alone.",
    "It applies to the pharmacy, every doctor who prescribes, the nurses and the management.",
    "The medicine committee and the medicine list are good practice and are marked so. Where a line follows a "
    "rule of law, the rule is named in the text."],
  topics=[
    ("The medicine list (good practice)", [
      "The hospital keeps one written list of the medicines it uses, matched to its patients and to the services it "
      "offers. This list is called the formulary.",
      "The committee decides which medicines go on the list. It can use the National List of Essential Medicines "
      "2022 as a guide. That list marks each medicine with the level of care (primary, secondary or tertiary) at "
      "which it is seen as essential.",
      "The committee reviews the list when a new service starts, when a safety alert about a medicine is received, "
      "and on the dates written in its terms of reference.",
      "The list is kept where every doctor and the pharmacy can see it. Only the current version is in use.",
      "The list covers every place where medicines are kept: the main pharmacy, the emergency kits, the "
      "procedure-room kits and the ward stock (good practice). Each medicine on the list shows where it is "
      "stocked."]),
    ("The committee (good practice)", [
      "The management forms a committee with members from the main clinical departments, nursing, the pharmacy "
      "and the administration. The management gives it a clear mandate and supports it, because a committee does "
      "not work without senior support. Its aim is the safe and effective use of medicines in the hospital.",
      "The committee works to written terms of reference. The pharmacy and the use of medicines follow the written "
      "guidance the committee approves.",
      "Every meeting is minuted. The minutes show who came, what was decided, who will act and by when.",
      "The committee looks at how medicines are used, at reactions to medicines and at medicine errors, and "
      "decides what to change."]),
    ("Buying medicines on the list", [
      "The hospital buys only from licensed manufacturers or dealers. Schedule K item 5A(4) of the Drugs Rules, "
      "1945 asks the same of hospitals run or supported by Government or a local body.",
      "Where the pharmacy holds a sale licence, it keeps a purchase record as rule 65(4) of the Drugs Rules, 1945 "
      "requires. The record shows the date, the seller's name, address and licence number, the drug, the quantity "
      "and batch number, and the maker. Purchase bills are numbered in order and kept in date order.",
      "Records are kept for not less than two years from the last entry (rule 65(7)).",
      "When the hospital buys a Schedule H, H1 or Schedule X drug, the seller may supply it to a hospital only "
      "against a signed order in writing, which the seller keeps for two years (rule 65(9)(b)). The hospital "
      "therefore gives a signed written order for these drugs.",
      "Rule 65(2) says a drug supplied on a doctor's prescription, other than by wholesale, is supplied only by or "
      "under the personal supervision of a registered pharmacist.",
      "Whether a private hospital pharmacy needs a sale licence is a question for a lawyer or the State Drugs "
      "Control office. Schedule K item 5A is written for hospitals maintained or supported by Government or a "
      "local body, and frees them from the sale licence on conditions."]),
    ("Medicines that are not on the list (good practice)", [
      "A medicine that is not on the list is bought only on a written request from the doctor, with the reason, "
      "approved by a second person named in the SOP.",
      "Every such request is entered in a register.",
      "In an emergency the medicine may be arranged first. The written request and the approval are completed "
      "as soon as the emergency is over.",
      "The committee reads the register and decides whether a medicine should be added to the list."]),
    ("When the pharmacy is closed (good practice)", [
      "The committee decides which medicines are kept as a night stock for patients already in the hospital, and "
      "where the stock is kept.",
      "A nurse takes a medicine from the night stock only on a doctor's order. The patient's identity, the "
      "medicine and the amount are written in the withdrawal log.",
      "The pharmacist checks the log against the night stock on the next working day and refills the stock. Any "
      "difference is reported as an incident.",
      "Narcotic and psychotropic medicines are not part of the night stock unless policy MOM.8 and the rules of "
      "the State allow it. Rules differ from State to State, so each hospital checks its own."]),
    ("Implants and medical devices", [
      "The committee keeps a written list of the implants and devices the hospital may use, with the criteria for "
      "each.",
      "All medical devices in India are regulated under the Medical Devices Rules, 2017. Before approving a "
      "device, the committee asks the supplier for proof of its licence or registration under those Rules (good "
      "practice).",
      "A device that is not on the list is not used until it is approved and the approval is recorded.",
      "Counselling of the patient, checks on the supplier and tracing of each implant are in policy MOM.9."]),
    ("Doctors follow the list", [
      "Doctors prescribe from the current list.",
      "The pharmacist checks each prescription against the formulary and guidelines, as regulation 9.1(f)(vii) of "
      "the Pharmacy Practice Regulations, 2015 expects.",
      "A prescription outside the list is entered in the off-list log with the doctor's reason (good practice). "
      "The committee reviews the log and decides on teaching, a change to the list, or a limit."]),
  ],
  req=[("MOM.1.a", "Commitment", "Keep a medicine list that suits the patients and the services", "2.1"),
       ("MOM.1.b", "CORE*", "A committee of different professions guides the pharmacy and medicine use, with written "
                            "guidance", "2.2"),
       ("MOM.1.c", "Commitment*", "Written steps for buying medicines, on the list and not on the list",
        "2.3, 2.4"),
       ("MOM.1.d", "Commitment*", "A written way to get a medicine when the pharmacy is closed", "2.5"),
       ("MOM.1.e", "Commitment", "Implants and devices are used only as the set criteria allow", "2.6"),
       ("MOM.1.f", "Excellence", "Doctors prescribe from the current list", "2.7")],
  refs=["NABH", "DRULES", "PCIREG", "WHODTC", "NLEM", "JFMPC", "MDRFAQ", "MDR"])

S1 = dict(file="SOP_MOM.1.a_to_f_formulary_committee_governance.docx", no="«MOM/SOP/01»",
  short="SOP: Medicine Committee",
  title="Committee Oversight of Pharmacy and Medicine Management", codes="MOM.1.a to MOM.1.f",
  purpose="This procedure explains how the medicine list is made and kept, how the committee works, how medicines "
          "are bought, how a medicine is obtained when the pharmacy is closed, how implants and devices are "
          "approved, and how the hospital checks that doctors prescribe from the list.",
  sections=[
    ("Who does what", [("table", [
      ["Role", "What this person does under this SOP"],
      ["Management", "Forms the committee, approves its terms of reference and gives it the time to work."],
      ["Committee chairperson", "Runs the meetings and checks that earlier actions are closed."],
      ["Committee secretary", "Prepares the agenda, writes the minutes and keeps the records."],
      ["Pharmacist in charge", "Buys medicines, keeps purchase records and the night stock check, and flags "
                               "prescriptions outside the list."],
      ["Treating doctors", "Prescribe from the list, and write the request and reason for a medicine that is "
                           "not on it."],
      ["Nurse in charge", "Takes medicine from the night stock on a doctor's order and writes the log."]],
      [45, 120])]),
    ("Making and keeping the medicine list", [("steps", [
      "List the services the hospital offers and the common conditions it treats.",
      "For each condition, the doctors name the medicines they need.",
      "The committee may use the National List of Essential Medicines 2022 as a guide. It writes its reason when "
      "it adds a medicine that is not on that national list.",
      "The committee approves the list and enters the date and the changes in Record 01, with the places where "
      "each medicine is stocked: main pharmacy, emergency kit, procedure-room kit, ward stock or other.",
      "The pharmacy gives the approved list to every ward and clinic and removes the old copy when the new one "
      "is issued.",
      "Review the list when a new service starts, when a safety alert about a medicine is received, and on the "
      "dates written in the terms of reference. Enter every change in Record 01."])]),
    ("Running the committee", [("steps", [
      "Management names the members and writes the terms of reference: the purpose, the members, who chairs, who "
      "writes the minutes, and how often the committee meets (see the page \"Fill once before use\").",
      "Before each meeting the secretary prepares the agenda: changes to the list, requests for medicines not on "
      "the list (Record 03), night-stock withdrawals and any differences (Record 04), prescriptions outside the "
      "list (Record 06), and medicine errors and reactions that were reported.",
      "At the meeting, write each decision, the person who will act and the finishing date in Record 02.",
      "At the next meeting, the chairperson checks that earlier actions are closed.",
      "When the committee decides how a medicine task must be done (for example a new night-stock list), it "
      "writes the decision as guidance, dates it, and sends it to the people who need it."])]),
    ("Buying a medicine on the list", [("steps", [
      "Order only from a licensed manufacturer or dealer. Check the seller's licence number on the bill.",
      "When the medicines arrive, compare the medicine, quantity and batch with the bill.",
      "If the pharmacy holds a sale licence, enter in the purchase record: the date, the seller's name, address "
      "and licence number, the drug name, the quantity and batch number, and the maker. Number the purchase "
      "bills in order and keep them in date order (Drugs Rules, 1945, rule 65(4)).",
      "Keep the purchase records for not less than two years from the last entry (rule 65(7)).",
      "For a Schedule H, H1 or Schedule X drug, give the seller a signed order in writing. The seller keeps it for "
      "two years (rule 65(9)(b)).",
      "Give a medicine to a patient on a prescription only through, or under the personal supervision of, a "
      "registered pharmacist (rule 65(2))."]),
      "Note on the sale licence: rule 65 applies to a pharmacy that holds a retail sale licence. Schedule K item 5A "
      "is written for a hospital maintained or supported by Government or a local body, and frees it from the "
      "sale licence on conditions. Ask a lawyer or the State Drugs Control office whether your pharmacy needs a "
      "licence."]),
    ("A medicine that is not on the list", [("steps", [
      "The treating doctor writes a request with the patient's ID, the medicine, its strength and the quantity "
      "needed, the doctor's own name and role, the ward or department, and why the listed medicines will not do. "
      "Name the listed medicine that was tried or ruled out, and say what went wrong (good practice).",
      "The person named for approval (the pharmacist in charge, or a committee member) reads the request and "
      "approves or refuses it in writing.",
      "Enter the request in Record 03, with the decision (approved or refused), who decided and the date.",
      "The pharmacist buys the medicine as described in the section on buying.",
      "In an emergency the medicine may be arranged first. The doctor writes the request and the approver signs "
      "as soon as the emergency is over. Mark \"Yes\" in the urgent column of Record 03.",
      "The committee reads Record 03 at its meetings. If the same medicine is asked for again and again, it "
      "considers adding it to the list."])]),
    ("When the pharmacy is closed", [
      ("h2", "Setting up the night stock"),
      ("steps", [
        "The committee decides which medicines are kept as a night stock and how much of each.",
        "Keep the stock in a locked place. Name the person who holds the key (see the page \"Fill once before "
        "use\").",
        "Put the list of the night stock on the cupboard."]),
      ("h2", "Taking a medicine"),
      ("steps", [
        "The nurse in charge checks that a doctor has ordered the medicine and checks the patient's identity.",
        "Take only what the order needs.",
        "At once, write in Record 04: the date and time, the patient's ID, the medicine and the amount, and that "
        "the order was seen.",
        "If the medicine needed is not in the night stock, the doctor in charge decides what to do. The hospital "
        "writes whom to call on the page \"Fill once before use\"."]),
      ("h2", "The next working day"),
      ("steps", [
        "The pharmacist counts the night stock and compares it with Record 04.",
        "Refill the stock and sign Record 04.",
        "If the stock and the log do not agree, report it as an incident and bring it to the committee."]),
      "Narcotic and psychotropic medicines follow policy MOM.8 and the rules of the State. Rules differ from State "
      "to State, so each hospital checks its own."]),
    ("Implants and medical devices", [("steps", [
      "The committee keeps a list of the implants and devices that may be used, with the use and the criteria "
      "for each (Record 05).",
      "Before approving a device, ask the supplier for proof of the device's licence or registration under the "
      "Medical Devices Rules, 2017. All medical devices in India are regulated under these Rules.",
      "Write the date of approval and who approved it in Record 05.",
      "Do not use a device that is not on the list until it is approved and the approval is recorded.",
      "Counselling of the patient, checks on the supplier and tracing of each implant are done as written in "
      "policy and SOP MOM.9."])]),
    ("Checking that doctors follow the list", [("steps", [
      "The pharmacist checks each prescription against the formulary and guidelines (Pharmacy Practice "
      "Regulations, 2015, regulation 9.1(f)(vii)).",
      "If a medicine is not on the list, the pharmacist enters it in Record 06 with the doctor's reason, and "
      "tells the doctor.",
      "The committee reads Record 06 at its meetings.",
      "It decides what to do: teach the doctors, change the list, or set a limit. Write the decision in "
      "Record 02."])]),
  ],
  refs=["DRULES", "PCIREG", "WHODTC", "NLEM", "JFMPC", "MDRFAQ", "MDR"],
  map=[["Who does what", "NABH (2022)"],
       ["Making and keeping the medicine list", "National list of essential medicines 2022; Saravdekar et al. (2019)"],
       ["Running the committee", "Holloway & Green (2003); NABH (2022)"],
       ["Buying a medicine on the list", "The Drugs Rules, 1945"],
       ["A medicine that is not on the list", "The Drugs Rules, 1945; NABH (2022)"],
       ["When the pharmacy is closed", "NABH (2022); good practice of the hospital (no Indian rule found)"],
       ["Implants and medical devices", "Central Drugs Standard Control Organization (n.d.); The Medical Devices "
                                        "Rules, 2017"],
       ["Checking that doctors follow the list", "Pharmacy Council of India (2015)"]],
  fill=["Hospital name", "Names and designations of committee members; who chairs and who is secretary",
        "How often the committee meets and how often the list is reviewed (the terms of reference)",
        "Where the current medicine list is kept",
        "Every store and kit where medicines are kept (main pharmacy, emergency kits, procedure-room kits, ward "
        "stock, others)",
        "Who approves a medicine that is not on the list (by role and name)",
        "Where the night stock is kept and who holds the key",
        "Whom to call when a medicine is not in the night stock (name and phone), for example the pharmacist on "
        "call or a nearby licensed pharmacy that is open",
        "Whether the pharmacy holds a sale licence (licence number and valid-until date), after taking advice",
        "Name and phone of the State Drugs Control office"])
