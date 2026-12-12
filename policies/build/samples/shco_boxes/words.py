# -*- coding: utf-8 -*-
"""Green box 4, "Words used in this record": plain meanings of the terms a stranger may not know.
Our own plain-language explanations (good practice, not NABH text). Mk asked for this on 11 Dec 2026.
Each entry: (label, regex that finds the term in the record, meaning, inline, only)
 inline = True: do not show when box 1 already explains the term in the same words.
 only   = None, or a tuple of record-name prefixes the entry is limited to."""
import re

E = []


def add(label, rx, meaning, inline=False, only=None):
    E.append((label, re.compile(rx), meaning, inline, only))


# ---- medicine management (MOM) ----
add("Approved medicine list (formulary)",
    r"approved medicine list|formulary|approved-list|approved list(?! of emergency)",
    "The list of medicines this hospital has chosen to stock and use. The medicine committee decides what goes on it.")
add("Medicine committee", r"medicine committee",
    "The group of doctors, nurses, pharmacists and managers that decides which medicines the hospital uses and "
    "checks how they are used. It is often called the Drugs and Therapeutics Committee.")
add("Approved emergency medicines list", r"approved emergency medicines list|approved list of emergency",
    "The list of medicines the hospital has approved for emergency carts and trays.")
add("Master layout", r"master layout",
    "The fixed plan of which item goes where in an emergency cart or tray, so that every cart looks the same.")
add("Stock register", r"\bregister\b|Stock by register",
    "The book or sheet in which every receipt, issue and balance of a medicine is written, so that the stock "
    "that should be there is known.",
    only=("MOM.2_Record_02", "MOM.8_Record_03", "MOM.8_Record_05", "MOM.8_Record_06"))
add("High-risk medicines", r"[Hh]igh-risk (?:medicine|list|order)|High-risk and",
    "Medicines that can cause serious harm if given wrongly, for example insulin. The hospital keeps its own list.",
    only=("MOM.",))
add("Look-alike, sound-alike medicines", r"[Ll]ook-alike",
    "Medicines whose names or packs look or sound alike, so that they are easy to mix up.")
add("Narcotic and psychotropic medicines", r"[Nn]arcotic|[Pp]sychotropic",
    "Strong medicines controlled by the Narcotic Drugs and Psychotropic Substances (NDPS) Act, 1985, because they "
    "can be misused. They need special storage and registers.")
add("Chemotherapy", r"[Cc]hemotherapy", "Medicines that kill or slow cancer cells. They can also harm staff who handle them.")
add("Radioactive agents", r"[Rr]adioactive agent",
    "Medicines that contain a radioactive substance, used for scans or treatment. They need special handling.")
add("Night stock", r"[Nn]ight stock",
    "A small stock of common medicines kept outside the pharmacy for use when the pharmacy is closed.")
add("Prescriber", r"[Pp]rescriber", "A doctor, or another person the law allows, who writes a prescription or order.")
add("Dispensing", r"[Dd]ispens", "Preparing a medicine against a prescription and handing it out.")
add("Generic name", r"[Gg]eneric name", "The name of the medicine's active ingredient, not the brand name.")
add("Route", r"\broute\b", "How a medicine enters the body, for example by mouth or by injection.", only=("MOM.",))
add("Batch", r"\b[Bb]atch\b",
    "The maker's lot number printed on the pack. It is used to trace a medicine if it is recalled.")
add("Recall", r"[Rr]ecall register|recall notice|Recall Register",
    "A notice from the maker or the regulator to take a medicine out of use because it may be unsafe.")
add("Countersign", r"[Cc]ountersign", "To sign later to confirm. A doctor countersigns a spoken order after it was acted on.")
add("Read back", r"[Rr]ead[- ]back|read back",
    "The person who took a spoken order or a critical result repeats it aloud to the giver, to confirm it was "
    "heard correctly.", inline=True)
add("Near miss", r"[Nn]ear miss", "A mistake that was caught before it reached the patient.", inline=False)
add("Bad drug reaction", r"[Bb]ad drug reaction",
    "A harmful, unintended reaction to a medicine given in the usual way. It is also called an adverse drug reaction.")
add("Tracing a line", r"[Ll]ine traced|Tubes and Lines",
    "Following a tube from the patient back to its source (bag, pump or connector) to be sure it is joined to the "
    "right place.", only=("MOM.6_Record_06",))
add("Implant", r"[Ii]mplant",
    "A device or part placed inside the body in an operation and left there, such as a joint or a stent.")
add("Goods-receipt register", r"[Gg]oods-receipt",
    "The register in which each item received from a seller is written when it arrives.")
add("Challan", r"[Cc]hallan", "The seller's delivery note or bill that comes with the goods.")
add("Audit", r"\b[Aa]udit\b",
    "A planned check of a sample of work against the rules, to see whether the rules are followed.",
    only=("MOM.",))
add("Spot check", r"[Ss]pot check", "A quick check of a few cases, done without warning.")
add("Registration number", r"[Rr]egistration (?:number|No)",
    "The number given by the medical, nursing or other council to a person who is licensed to practise.")
add("Council", r"\bCouncil\b", "The medical, nursing or other council that registered the person.", only=("MOM.4",))
# ---- general ----
add("ID", r"\bID\b", "Identification. A patient ID is the patient's own unique number in this hospital.")
add("Triage", r"[Tt]riage",
    "Sorting patients by how urgent their need is, so that the sickest are seen first.", inline=True)
add("Calibration", r"[Cc]alibration",
    "Checking a machine against a known standard and adjusting it so that its readings are correct.", inline=True)
add("Turnaround time", r"[Tt]urnaround|TAT",
    "The time from receiving the sample or doing the test to giving the report.", inline=True)
add("Critical result", r"[Cc]ritical (?:result|finding|laboratory|imaging)",
    "A result so abnormal that the patient may be in danger, so the doctor must be told at once.")
add("Contrast", r"[Cc]ontrast", "A dye given before some scans to show the body more clearly.")
add("Peer review", r"[Pp]eer review",
    "Another doctor checks a sample of images and reports for quality.", inline=True)
add("Antibody level", r"[Aa]ntibody", "A blood test that shows whether a vaccine has worked.")
add("MRI", r"\bMRI\b", "Magnetic resonance imaging: a scan that uses a strong magnet, so metal in the body can be dangerous.")
add("CT", r"\bCT\b", "Computed tomography: an X-ray scan that makes detailed pictures.")
add("AERB", r"\bAERB\b",
    "Atomic Energy Regulatory Board of India, which licenses equipment that uses radiation.")
add("PC-PNDT", r"PC-PNDT",
    "The Indian law on pre-conception and pre-natal diagnostic techniques. It bans sex selection and telling the "
    "sex of the baby.", inline=True)
add("SBAR", r"\bSBAR\b", "Situation, Background, Assessment, Recommendation: a fixed way of handing over a patient.", inline=True)
add("LAMA", r"\bLAMA\b|against medical advice|against advice",
    "Leaving against medical advice: the patient chooses to leave although the doctor advises staying.",
    inline=True)
add("Medico-legal", r"[Mm]edico-legal",
    "A case that may need the police or a court, such as an injury, a poisoning or a suspicious death.", inline=True)
add("MLC", r"\bMLC\b", "Medico-legal case.", inline=True)
add("Registrar", r"Registrar",
    "The Registrar of Births and Deaths, the government officer with whom every death is registered.", inline=True)
add("Vital signs", r"[Vv]ital signs", "Pulse, breathing rate, blood pressure and temperature.", inline=True)
add("BP", r"\bBP\b", "Blood pressure.")
add("SpO2", r"SpO2", "The oxygen level in the blood, read with a small sensor on the finger.", inline=True)
add("CO2 and EtCO2", r"\bCO2\b|EtCO2",
    "Carbon dioxide in the breath. EtCO2 is the amount at the end of a breath.", inline=True)
add("ICU", r"\bICU\b", "Intensive care unit.", inline=True)
add("OPD", r"\bOPD\b", "Outpatient department: where patients are seen without being admitted.")
add("IV", r"\bIV\b", "Given through a vein.")
add("OT", r"\bOT\b", "Operation theatre.")
add("ECG", r"\bECG\b", "A tracing of the heart's electrical activity.")
add("ALS", r"\bALS\b", "Advanced life support: the highest level of emergency treatment, given by a trained team.")
add("NS", r"\bNS\b", "Normal saline: salt water given through a vein.")
add("MR", r"\bMR (?:dose|vaccine)", "Measles-rubella vaccine.")
add("CPR", r"\bCPR\b", "Cardiopulmonary resuscitation: chest compressions and breaths to restart the heart and breathing.", inline=True)
add("Hb", r"\bHb\b|[Hh]aemoglobin", "Haemoglobin: the part of blood that carries oxygen. A low level means anaemia.", inline=True)
add("VTE", r"\bVTE\b", "Venous thromboembolism: a blood clot in a vein.", inline=True)
add("NSSK", r"\bNSSK\b",
    "Navjat Shishu Suraksha Karyakram: a Government of India training programme in basic newborn care and "
    "resuscitation.")
add("HvPI", r"HvPI", "Haemovigilance Programme of India: the national system for reporting reactions to blood transfusion.", inline=True)
add("NRS-2002", r"NRS-2002", "Nutritional Risk Screening 2002: a short score that finds patients at risk from poor nutrition.", inline=True)
add("Aldrete score", r"Aldrete",
    "A score of how well a patient has woken up after sedation or anaesthesia (for example movement, breathing, "
    "blood pressure, alertness and oxygen level).", inline=True)
add("Morse and Braden", r"Morse|Braden", "Morse Fall Scale scores the risk of a fall. Braden Scale scores the risk of a pressure sore.", inline=True)
add("Defibrillator", r"[Dd]efibrillator", "A machine that gives a shock to the heart to correct a dangerous rhythm.", inline=True)
add("Capnograph", r"[Cc]apnograph", "A monitor that reads carbon dioxide in the patient's breath.", inline=True)
add("Bag and mask", r"[Bb]ag and mask", "A hand-squeezed bag and face mask used to help a patient breathe.")
add("Sharps", r"[Ss]harps", "Needles, blades and other items that can cut or pierce the skin.")
add("Wrong-site event", r"[Ww]rong-site", "An operation or procedure done on the wrong body part or the wrong side.")
add("Counts", r"\bCounts\b|counts correct|Counts correct",
    "The check that all swabs, instruments and needles are accounted for before the wound is closed.",
    only=("COP.11_Record_04", "COP.11_Record_06"))
add("Component", r"[Cc]omponent", "A part of blood given on its own, such as red cells, platelets or plasma.",
    only=("COP.5",))
add("Set time", r"Set time", "The time the hospital has fixed for blood to reach the patient in an emergency.", only=("COP.5_Record_05",))
add("Table-top drill", r"table-top", "A drill done by talking through a scenario around a table, without moving people or equipment.")
add("Quality indicator", r"[Ii]ndicator", "A number that shows how well a service is working.", inline=True)
add("Barrier-free access", r"[Bb]arrier-free", "Ways in and around the hospital that people with a disability can use, such as ramps.")
add("Advance directive", r"[Aa]dvance directive", "A statement a patient wrote earlier about the treatment he or she would or would not want near the end of life.")
add("Primary and Secondary Medical Boards", r"Primary Board|Secondary Board",
    "The two medical boards that review a decision to stop life-prolonging treatment, as the Supreme Court of "
    "India's directions require.", only=("COP.6_Record_06",))
add("NRS", r"\bNRS\b(?!-)", "Numeric Rating Scale (for pain): the patient gives the pain a score from 0 (no pain) to 10 (worst pain).", only=("COP.13_Record_01",))
add("Magistrate", r"[Mm]agistrate", "The local judicial magistrate, who is informed of the decision.", only=("COP.6_Record_06",))
add("Restraint", r"[Rr]estraint", "Limiting a patient's movement, by physical means or by medicine, to prevent harm.", inline=False)
add("Transfusion committee", r"committee", "The hospital group that oversees the safe use of blood.", only=("COP.5_Record_06",))
add("Partograph", r"[Pp]artograph", "A chart that follows the progress of labour.", inline=True)
add("Early warning chart", r"[Ee]arly [Ww]arning", "A chart that scores the observations and shows when a patient is getting worse.", inline=True)

# ---- entries for policies and SOPs only (name contains "_DOC") ----
D = ("_DOC",)
add("SOP", r"\bSOP\b", "Standard operating procedure: the step-by-step written instruction for one task. Each policy has a matching SOP.", only=D)
add("Hospital Manual", r"Hospital Manual", "The Hospital Manual (2025) of the Directorate General of Health Services, Government of India. It is one of the sources used here.", only=D)
add("Medicine committee", r"\bcommittee\b", "The hospital's committee set up under policy MOM.1 to guide how medicines are chosen and used. It is often called the Drugs and Therapeutics Committee.", only=D)
add("Schedule H, H1 and X medicines", r"Schedule H|H1", "Medicines listed in the Schedules of the Drugs Rules, 1945, that may be sold only on a doctor's prescription. Schedules H1 and X have stricter controls.", only=D)
add("NCC MERP", r"NCC MERP", "The National Coordinating Council for Medication Error Reporting and Prevention of the United States.", only=D)
add("WHO", r"\bWHO\b", "World Health Organization.", only=D)
add("ISMP", r"\bISMP\b", "Institute for Safe Medication Practices: a safety body that publishes lists of high-alert and look-alike medicines.", only=D)
add("AERB", r"\bAERB\b", "Atomic Energy Regulatory Board of India, which licenses equipment that uses radiation.", only=D)
add("VED", r"\bVED\b", "Vital, Essential, Desirable: a way of sorting medicines by how important they are.", only=D)
add("FSN", r"\bFSN\b", "Fast-moving, Slow-moving, Non-moving: a way of sorting medicines by how fast they are used.", only=D)
add("FIFO", r"\bFIFO\b", "First in, first out: the stock that came in first is used first.", only=D)
add("Form MD-42", r"MD-42", "The form of the registration certificate for sellers of medical devices under the Medical Devices Rules, 2017.", only=D)
add("ICU", r"\bICU\b", "Intensive care unit.", only=D)
add("NLEM", r"\bNLEM\b|National List of Essential Medicines", "National List of Essential Medicines: the Government of India list of medicines that should be available to meet priority health needs.", only=D)


def _explained(rx, box1):
    """True when box 1 itself explains the term: 'term (meaning...)', '(... term ...)' or 'term: meaning'."""
    for m in rx.finditer(box1):
        after = box1[m.end():m.end() + 3]
        before = box1[max(0, m.start() - 32):m.start()]
        if "(" in after or after.lstrip().startswith(":"):
            return True
        if "(" in before and ")" not in before[before.rfind("("):]:
            return True
    return False


# ---- extra entries (12 Dec 2026, after Mk's live check) ----
add("Catheter days", r"[Cc]atheter days",
    "The total number of days that urinary catheters (thin tubes that drain urine) were in place, added up for all "
    "patients in the month.")
add("Per 1000", r"per 1000",
    "A rate. The number of events is divided by the days (or cases) and multiplied by 1000, so that different "
    "months can be compared.")
add("Ventilator", r"[Vv]entilator", "A machine that breathes for a patient who cannot breathe well alone.")
add("Pressure ulcer", r"[Pp]ressure ulcer", "A wound on the skin from lying or sitting in one place for too long. It is also called a bedsore.", inline=True)
add("Needle-stick injury", r"[Nn]eedle-?stick", "A skin prick from a used needle or other sharp item.", inline=True)
add("Read-back", r"[Rr]ead-?back", "The person who takes a spoken order reads it back to the doctor, to confirm it was heard correctly.", inline=True)
add("WHO", r"\bWHO\b", "World Health Organization.")
add("CDSCO", r"\bCDSCO\b", "Central Drugs Standard Control Organisation: the Government of India body that regulates drugs.", only=D)
add("Medicine list (formulary)", r"\bmedicine list\b|formulary|approved list",
    "The hospital's approved medicine list, also called the formulary: the medicines the hospital has chosen to stock and use. The medicine committee decides what goes on it (see policy MOM.1).", only=D)
add("Polypharmacy", r"[Pp]olypharmacy", "A patient taking many medicines at the same time.", only=D)
add("Contra-indicated", r"[Cc]ontra-?indicat", "A medicine that should not be given to this patient because it could cause harm.", only=D)
add("Levels (CORE, Commitment, Achievement, Excellence)", r"\bCommitment\b|\bCORE\b|\bAchievement\b|\bExcellence\b",
    "NABH sorts each requirement into a level. CORE: must be in place to keep care and people safe, checked in every assessment. Commitment: checked at the final assessment, the base for accreditation. Achievement: checked at surveillance, a follow-up check after accreditation is given. Excellence: checked at re-accreditation, when accreditation is renewed. A star (*) means the standard asks for written guidance.", only=D)

INITIALS = ("AB", "CD", "EF", "GH", "IJ", "KL", "XY", "PQ")


def select(name, title, box1, cols, example, extra):
    """Return [(label, meaning)] for the record."""
    body = " ".join([title, box1, " ".join(cols), " ".join(str(x) for x in example), extra])
    out = []
    for label, rx, meaning, inline, only in E:
        if only and not any((p in name) if p.startswith("_") else name.startswith(p) for p in only):
            continue
        if not rx.search(body):
            continue
        if inline and _explained(rx, box1):
            continue
        out.append((label, meaning))
    ini = []
    for tok in re.findall(r"(?<![A-Za-z])[A-Z]{2}(?![A-Za-z])", " ".join(str(x) for x in example)):
        if tok in INITIALS and tok not in ini:
            ini.append(tok)
    if ini:
        out.append((", ".join(ini) + " in the shaded row",
                    "Made-up initials of staff. They are only part of the training example, not real people."))
    return out


def box(name, title, box1, cols, example, extra):
    items = select(name, title, box1, cols, example, extra)
    if not items:
        return None
    return ("Words used in this record (our own plain-language meanings)",
            "\n".join(f"{a}: {b}" for a, b in items))


def doc_items(name, text):
    """Words section for a policy or SOP: name like 'MOM.3_DOC'."""
    seen, out = set(), []
    for a, b in select(name, "", "", [], [], text):
        if a.endswith("in the shaded row") or a in seen or a == "Approved medicine list (formulary)":
            continue
        seen.add(a)
        out.append((a, b))
    return out
