# -*- coding: utf-8 -*-
"""MOM.2 policy and SOP. Content rules: SHCO_WRITING_RULES.md (no source, no line)."""
H = "«Hospital Name»"

P2 = dict(n=2, title="Policy on Safe Storage and Ready Availability of Medicines",
  purpose=[
    "To make sure the medicines in " + H + " are stored so that they stay fit for use, that stock is controlled, "
    "that high-risk and look-alike medicines get extra care, and that emergency medicines are listed, kept the same "
    "way everywhere and always ready.",
    "It applies to the pharmacy, every ward, clinic and emergency area that keeps medicines, the nurses, the "
    "doctors and the management.",
    "Where a line follows a rule of law, the rule is named in the text. Lines taken from the Ministry's Hospital "
    "Manual or from WHO say so. All other lines are good practice and are marked so."],
  topics=[
    ("Clean, safe and secure storage", [
      "Medicines are kept in a clean place, in cupboards or containers that stop the medicine from spoiling and "
      "keep dust out. The place is locked when nobody is there (good practice).",
      "Each medicine is stored as its maker says on the label or leaflet, for example the temperature and the "
      "need for protection from light. The hospital does not set its own figures. The Hospital Manual asks for "
      "storage that is clean, safe and secure and follows the maker's advice. Safe storage of drugs is also part "
      "of the practice of pharmacy as the Pharmacy Practice Regulations, 2015 define it (regulation 2(b)).",
      "Where the pharmacy holds a retail sale licence, rule 64(1) of the Drugs Rules, 1945 requires premises that "
      "are adequate and have proper storage for keeping drugs in good condition. For a pharmacy, Schedule N adds "
      "that the premises are dry, well lit and ventilated, that drugs are kept in a room and in containers that "
      "suit their nature and stop spoilage, and that containers are closed tightly against dust.",
      "Schedule N also asks for a cupboard with lock and key for poisons, clearly marked with the word POISON in "
      "red letters on a white background, and a special label or the words TO BE DILUTED on containers of "
      "concentrated solutions.",
      "Narcotic and psychotropic medicines follow policy MOM.8 and the rules of the State. Rules differ from "
      "State to State, so each hospital checks its own.",
      "Whether the pharmacy needs a sale licence is a question for a lawyer or the State Drugs Control office "
      "(see policy MOM.1)."]),
    ("Stock control", [
      "The hospital works to a written stock method. The Hospital Manual names methods such as VED (sorting "
      "medicines as vital, essential or desirable), FSN (sorting them as fast moving, slow moving or not moving) "
      "and FIFO (the stock that came in first goes out first).",
      "The pharmacy keeps a register of stock received and issued. Each ward or area that holds stock keeps a "
      "register of what it receives and uses. The Hospital Manual asks for this.",
      "In the pharmacy the Hospital Manual asks for the dispensed-drug stock to be reconciled each day, with "
      "surprise checks by the medical officer in charge. Ward and area stock is checked from time to time. The "
      "hospital writes how often on the page \"Fill once before use\".",
      "A medicine that is likely to run out and is vital to patients is watched so that it does not run out. "
      "The Hospital Manual asks that vital and essential drugs are not out of stock.",
      "A list of stock and expiry dates is given to the doctors from time to time, as the Hospital Manual asks. "
      "The hospital writes how often."]),
    ("Medicines that are expired or not fit for use", [
      "Before a medicine is dispensed the pharmacist makes sure it has not expired (Pharmacy Practice "
      "Regulations, 2015, regulation 9.1(g)(ii)). An expired medicine is never given to a patient.",
      "Medicines close to expiry are kept apart from the rest of the stock, and short-expiry and expired medicines "
      "are reported to the medical officer in charge, as the Hospital Manual asks.",
      "A medicine that is expired, damaged, has a broken seal or was kept outside the label's conditions is not "
      "used. It is moved to a marked place away from usable stock and entered in a log (good practice).",
      "The pharmacist decides what happens next. Disposal follows the hospital's waste policy; this policy does "
      "not set disposal rules."]),
    ("High-risk and look-alike medicines", [
      "The hospital keeps a written list of its high-risk medicines (those that cause serious harm when used "
      "wrongly) and a written list of look-alike, sound-alike medicines (names or packs that are easily mixed "
      "up). The Hospital Manual asks for both lists.",
      "The medicine committee prepares the lists from the hospital's own medicine list and approves them. WHO suggests that "
      "the hospital reviews the look-alike, sound-alike medicines it uses each year. A published list of another "
      "owner, such as the lists of the Institute for Safe Medication Practices (ISMP), may help the medicine committee. If "
      "the hospital uses such a list, it first takes the owner's permission.",
      "Safeguards in the store follow WHO's suggestions: keep confusing medicines in separate places, or not in "
      "alphabetical order (for example by bin number); use bold lettering and different colours on labels, bins "
      "and shelves; and use tall-man lettering, which means writing the part of a name that differs in capital "
      "letters. The Hospital Manual also asks that different strengths of the same drug are kept apart.",
      "WHO notes that medicines with a high risk of harm, such as concentrated electrolyte solutions, can be kept "
      "in a controlled place so that nobody gives them without dilution.",
      "The lists are displayed where medicines are picked and given."]),
    ("High-risk medicines kept outside the pharmacy", [
      "A high-risk medicine is kept in a ward or area only where it is clinically needed (good practice, as the "
      "NABH standard asks).",
      "The medicine committee names each such area and the high-risk medicines it may keep, and records its approval. The "
      "same safeguards as in section 2.4 apply there.",
      "The Hospital Manual asks that in the operation theatre and ICU high-risk medicines are kept apart and "
      "controlled.",
      "The pharmacist checks these areas and writes the result in the log."]),
    ("The emergency medicine list and the same layout everywhere", [
      "The medicine committee defines the list of emergency medicines for each emergency area, crash cart or emergency "
      "tray. The list is displayed with it. The Hospital Manual asks for this. No Indian law found fixes the "
      "contents; the doctors decide.",
      "Every cart or tray of the same type is laid out the same way, so that a nurse can find any medicine in any "
      "unit. The Hospital Manual asks for emergency medicines to be stored uniformly.",
      "The pharmacist issues a master layout. The layout of each cart or tray is checked against it and any "
      "difference is corrected and written down."]),
    ("Emergency medicines are always ready", [
      "Emergency medicines are kept available all the time and replaced promptly when used. The Hospital Manual "
      "asks for this and for a daily checklist for the crash cart.",
      "The nurse checks that each item is present and not expired and that the seal is whole, and signs the "
      "checklist. The hospital writes how often on the page \"Fill once before use\".",
      "When an item is used the nurse asks the pharmacy for a replacement at once. The pharmacy refills it. When "
      "the pharmacy is closed the night stock is used as set out in policy MOM.1. The time limit for refilling is "
      "written by the hospital.",
      "If an emergency medicine is missing, the nurse tells the doctor in charge at once and the item is "
      "replaced as soon as possible."]),
  ],
  req=[("MOM.2.a", "CORE", "Medicines are stored clean, safe and secure, as the maker advises", "2.1, 2.3"),
       ("MOM.2.b", "Commitment", "Sound stock control guides storage everywhere in the hospital", "2.2, 2.3"),
       ("MOM.2.c", "CORE*", "A list and a way of storing high-risk and look-alike medicines", "2.4"),
       ("MOM.2.d", "Achievement", "High-risk medicines are kept only where clinically needed", "2.5"),
       ("MOM.2.e", "Commitment*", "The emergency medicine list is defined and stored the same way", "2.6"),
       ("MOM.2.f", "CORE", "Emergency medicines are always available and replaced promptly", "2.7")],
  refs=["NABH", "DRSTORE", "PCIREG2", "DGHSM", "WHOHR", "WHOLASA"])


S2 = dict(file="SOP_MOM.2.a_to_f_medication_storage_availability.docx", no="«MOM/SOP/02»",
  short="SOP: Storage of Medicines",
  title="Safe Storage and Ready Availability of Medicines", codes="MOM.2.a to MOM.2.f",
  purpose="This procedure explains how medicines are stored, how stock is controlled, how an unfit medicine is "
          "handled, how high-risk and look-alike medicines are kept safe, and how emergency medicines are listed, "
          "laid out and kept ready.",
  sections=[
    ("Who does what", [("table", [
      ["Role", "What this person does under this SOP"],
      ["Pharmacist in charge", "Checks storage places, keeps the stock registers, manages the lists of high-risk and "
                               "look-alike medicines with the medicine committee, and issues the master layout for "
                               "emergency trays."],
      ["Nurse in charge of a ward or area", "Keeps the area's medicines as this SOP says, writes the checklists and "
                                            "asks the pharmacy for refills."],
      ["Committee", "Approves the lists of high-risk, look-alike and emergency medicines, and the areas that may "
                    "keep high-risk medicines."],
      ["Doctor in charge", "Decides what to do when an emergency medicine is missing."],
      ["Any staff member", "Does not use a medicine that is expired or not fit for use, and reports it."]],
      [45, 120])]),
    ("Storing medicines", [("steps", [
      "Keep medicines in a clean, dry, well-lit and ventilated place, in cupboards or containers that keep dust out "
      "and protect the medicine.",
      "Read the label or leaflet of each medicine and store it as the maker says, for example in a refrigerator or "
      "away from light. Do not use a figure of your own.",
      "Keep the store locked when nobody is there.",
      "Keep poisons in a cupboard with lock and key, clearly marked POISON in red letters on a white background. "
      "Mark containers of concentrated solutions with a special label or the words TO BE DILUTED. (Drugs Rules, "
      "1945, Schedule N, for a pharmacy.)",
      "For a medicine that must be kept cold or protected from light, write the reading or check in Record 01 each "
      "time the hospital's schedule says (see the page \"Fill once before use\").",
      "If a reading is outside what the label allows, do not use the medicine until the pharmacist has decided. "
      "Write the action in Record 01.",
      "Narcotic and psychotropic medicines follow policy and SOP MOM.8 and the rules of the State. Rules differ "
      "from State to State, so each hospital checks its own."]),
      "Note on the sale licence: rule 64(1) and Schedule N of the Drugs Rules, 1945 apply to a pharmacy that "
      "holds a retail sale licence. Ask a lawyer or the State Drugs Control office whether your pharmacy needs a "
      "licence."]),
    ("Stock control", [("steps", [
      "Use the hospital's written stock method, for example FIFO (first in, first out). The Hospital Manual also "
      "names VED and FSN, which sort medicines by importance and by how fast they move.",
      "Keep a register of stock received and issued in the pharmacy and in each area that holds stock.",
      "In the pharmacy, reconcile the dispensed-drug stock as often as the hospital decides (the Hospital Manual "
      "asks for each day). The medical officer in charge also makes surprise checks.",
      "Count the stock and compare it with the register. Write the counts in Record 02.",
      "If the count and the register differ, find out why and write the result in Record 02. Report a loss or "
      "unexplained difference to the pharmacist in charge.",
      "Watch medicines that are vital to patients so that they do not run out.",
      "Give the doctors a list of stock and expiry dates as often as the hospital decides."])]),
    ("Medicines that are expired or not fit for use", [("steps", [
      "Before dispensing, the pharmacist checks the expiry date. Never dispense or give an expired medicine "
      "(Pharmacy Practice Regulations, 2015, regulation 9.1(g)(ii)).",
      "Keep medicines that are close to expiry apart from the rest of the stock. Report short-expiry and expired "
      "medicines to the medical officer in charge.",
      "If you find a medicine that is expired, damaged, has a broken seal or was kept outside the label's "
      "conditions, do not use it. Move it to the marked place for unfit medicines.",
      "Write it in Record 07: date and time, medicine and batch, reason, who found it, whom you told and what was "
      "done.",
      "The pharmacist decides what happens next. Disposal follows the hospital's waste policy."])]),
    ("High-risk and look-alike medicines", [
      ("h2", "Making the lists"),
      ("steps", [
        "The pharmacist and the medicine committee take the hospital's medicine list and mark the medicines that cause "
        "serious harm if used wrongly. This is the high-risk list.",
        "They mark the medicines whose names or packs look or sound alike. This is the look-alike, sound-alike "
        "list. WHO suggests reviewing it each year.",
        "The medicine committee approves both lists and writes the date in Record 03.",
        "If you use a published list of another owner, such as the ISMP lists, take the owner's permission first.",
        "Display the lists where medicines are picked and given."]),
      ("h2", "Keeping them safe in the store"),
      ("steps", [
        "Keep look-alike medicines in separate places, or not in alphabetical order, for example by bin number.",
        "Use bold lettering and different colours on labels, bins and shelves.",
        "Use tall-man lettering, which means writing the part of a name that differs in capital letters.",
        "Keep different strengths of the same drug apart.",
        "Keep concentrated electrolyte solutions in a controlled place so they are not given without dilution.",
        "The pharmacist checks the safeguards and writes the result in Record 03."])]),
    ("High-risk medicines kept outside the pharmacy", [("steps", [
      "A high-risk medicine is kept in a ward or area only where it is clinically needed.",
      "The medicine committee names the area and the medicines it may keep, and writes the approval in Record 04.",
      "Apply the same safeguards as in the section above.",
      "The pharmacist checks these areas as often as the hospital decides and writes the result in Record 04.",
      "Refill only through the pharmacy."])]),
    ("The emergency medicine list and the layout", [("steps", [
      "The medicine committee, with the doctors, writes the list of emergency medicines for each emergency area, crash cart "
      "or tray.",
      "Display the list with the cart or tray.",
      "The pharmacist issues a master layout. Every cart or tray of the same type is set out the same way.",
      "Check each cart or tray against the master layout and write the result in Record 05. Correct any "
      "difference."])]),
    ("Keeping emergency medicines ready", [("steps", [
      "The nurse checks the emergency medicines as often as the hospital decides (the Hospital Manual uses a daily "
      "checklist). Check that every item is present, that none is expired and that the seal is whole.",
      "Sign Record 06 at each check.",
      "When an item is used, write it in Record 06 and ask the pharmacy for a replacement at once.",
      "The pharmacy refills it and writes who refilled it and when. When the pharmacy is closed, use the night "
      "stock as set out in SOP MOM.1.",
      "If an emergency medicine is missing, tell the doctor in charge at once. Write the action in Record 06.",
      "If a refill takes longer than the hospital's time limit, report it as an incident and bring it to the "
      "medicine committee."])]),
  ],
  refs=["DRSTORE", "PCIREG2", "DGHSM", "WHOHR", "WHOLASA"],
  map=[["Who does what", "NABH (2022)"],
       ["Storing medicines", "The Drugs Rules, 1945; Pharmacy Council of India (2015); Directorate General of Health "
                             "Services (2025)"],
       ["Stock control", "Directorate General of Health Services (2025)"],
       ["Medicines that are expired or not fit for use", "Pharmacy Council of India (2015); Directorate General of "
                                                          "Health Services (2025)"],
       ["High-risk and look-alike medicines", "Directorate General of Health Services (2025); WHO (2007); WHO "
                                              "(2019)"],
       ["High-risk medicines kept outside the pharmacy", "NABH (2022); Directorate General of Health Services "
                                                         "(2025); WHO (2019)"],
       ["The emergency medicine list and the layout", "NABH (2022); Directorate General of Health Services (2025)"],
       ["Keeping emergency medicines ready", "NABH (2022); Directorate General of Health Services (2025)"]],
  fill=["Hospital name", "Who is in charge of each storage place (pharmacy, ward, emergency area)",
        "How often the temperature or storage condition is checked for medicines that must be kept cold or "
        "protected from light",
        "How often stock is counted in the pharmacy and in each area, and how often the stock and expiry list goes "
        "to the doctors",
        "Where the lists of high-risk and look-alike medicines are kept, and who approves them",
        "The areas that may keep high-risk medicines, and how often they are checked",
        "How often the emergency medicines are checked, and the time limit for refilling after use",
        "Where the place for unfit medicines is",
        "Whom to call when an emergency medicine is missing (name and phone)",
        "Whether the pharmacy holds a sale licence (licence number and valid-until date), after taking advice"])
