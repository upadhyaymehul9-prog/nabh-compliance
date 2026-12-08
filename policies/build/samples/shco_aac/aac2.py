# -*- coding: utf-8 -*-
"""AAC.2: the approved sample policy, and its approved SOP split into the three AAC.2 SOPs."""
import re

from docx import Document
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

import engine as E
from engine import B, OUT

SAMPLE = B.HERE


def _text(el):
    return "".join(t.text or "" for t in el.iter(qn("w:t")))


def _style(doc, el):
    if el.tag != qn("w:p"):
        return ""
    return getattr(Paragraph(el, doc._body).style, "name", "")


SPLIT = [
    # file, number, short, title, codes, sample sections, reference keys, map rows
    ("SOP_AAC.2.a_registration_admission.docx", "«AAC/SOP/02A»", "SOP: Registration and Admission",
     "Registration, Identification and Admission of Patients", "AAC.2.a, AAC.2.b, AAC.2.c",
     ["2", "4", "5", "6", "10", "11", "12", "13"],
     ["Person in charge of registration and admission", "How our patient ID number looks",
      "Police station phone number"]),
    ("SOP_AAC.2.d_e_bed_availability_and_prioritization.docx", "«AAC/SOP/02B»", "SOP: Beds and Priority",
     "Triage, Priority of Care and Non-Availability of Beds", "AAC.2.d, AAC.2.e",
     ["2", "3", "7"],
     ["Who decides when no bed is free", "Staff trained in triage", "Nearby referral hospitals and phone numbers",
      "Ambulance phone number"]),
    ("SOP_AAC.2.f_transfer_referral.docx", "«AAC/SOP/02C»", "SOP: Transfer and Referral",
     "Transfer and Referral of Patients", "AAC.2.f", ["2", "8", "9"],
     ["Nearby referral hospitals and phone numbers", "Ambulance phone number", "Who approves a transfer"]),
]


RECORDS = {
    "SOP_AAC.2.a_registration_admission.docx": [
        "Registration and admission: AAC.2 Record 01.", "Unidentified patient: AAC.2 Record 02.",
        "Check for duplicate ID numbers: AAC.2 Record 03.", "Patient not accepted: AAC.2 Record 04."],
    "SOP_AAC.2.d_e_bed_availability_and_prioritization.docx": [
        "No bed available: AAC.2 Record 05.", "Triage and priority: AAC.2 Record 06."],
    "SOP_AAC.2.f_transfer_referral.docx": ["Every transfer or referral: AAC.2 Record 07."],
}


def build():
    import shutil
    shutil.copy(SAMPLE / "SHCO AAC.2 Policy sample.docx", OUT / "policies" / "AAC.2_v2_master.docx")
    for spec in SPLIT:
        _sop(*spec)


def _sop(file, no, short, title, codes, keep, fill):
    src = Document(SAMPLE / "SHCO AAC.2 SOP sample.docx")
    body = src.element.body
    blocks, refs, mapping, current = {}, [], [], None
    for el in body:
        if _style(src, el) == "Heading 1":
            m = re.match(r"(\d+)\. ", _text(el))
            current = m.group(1) if m else _text(el)
        if current:
            blocks.setdefault(current, []).append(el)
    ref_block = blocks["17"]
    for el in ref_block:
        if el.tag == qn("w:p") and _style(src, el) == "List Paragraph":
            hl = el.find(qn("w:hyperlink"))
            url = src.part.rels[hl.get(qn("r:id"))].target_ref if hl is not None else None
            text = "".join(t.text or "" for r in el.findall(qn("w:r")) for t in r.findall(qn("w:t")))
            refs.append((text, url))
        if el.tag == qn("w:tbl"):
            for tr in el.findall(qn("w:tr"))[1:]:
                a, b = [_text(c) for c in tr.findall(qn("w:tc"))]
                mapping.append((a, b))

    doc, kit = B.shell(no, short)
    A, table, _ = E.writer(doc, kit)
    A("title", "Standard Operating Procedure: " + title)
    A("title", E.H)
    A("p", "NABH SHCO codes: " + codes)
    B.grid(doc, B.control_rows(no), [45, 120], bold_first_col=True)
    A("p", "The references for this document are listed at the end. Fill the page \"Fill once before use\", "
           "at the end, before approval.")
    A("h1", "1. Purpose")
    A("p", "This procedure covers: " + title.lower() + " at " + E.H + ".")

    new_no = {old: str(i) for i, old in enumerate(keep, 2)}
    used = []
    for old in keep:
        for el in blocks[old]:
            clone = __import__("copy").deepcopy(el)
            st = _style(src, el)
            if st in ("Heading 1", "Heading 2"):
                ts = [t for t in clone.iter(qn("w:t")) if t.text]
                ts[0].text = re.sub(r"^" + old + r"(?=\.)", new_no[old], ts[0].text)
            for t in clone.iter(qn("w:t")):
                if t.text:
                    t.text = re.sub(r"(as )?(described )?(in )?section 9", "as described in the transfer SOP (AAC.2.f)"
                                    if "9" not in keep else "as described in section " + new_no.get("9", "9"), t.text)
            B.add(doc, clone)
        used.append(old)
    n = len(keep) + 2
    if file == "SOP_AAC.2.f_transfer_referral.docx":
        A("h1", f"{n}. Glasgow Coma Scale (GCS)")
        A("p", "The GCS shows how awake a patient is. Check three things, score the best response seen in each, "
               "and add the scores. The total is from 3 (lowest) to 15 (fully alert).")
        table([["Score", "Eye opening", "Speech", "Movement"],
               ["6", "-", "-", "Obeys a two-part request"],
               ["5", "-", "Knows name, place and date", "Hand reaches above the collar bone to the pressure"],
               ["4", "Opens on own", "Talks but confused", "Bends the elbow quickly, in a normal way"],
               ["3", "Opens to voice", "Single words", "Bends the elbow in a clearly abnormal way"],
               ["2", "Opens to pressure", "Only sounds", "Straightens the arm at the elbow"],
               ["1", "Does not open", "No sound", "No movement"]], [18, 35, 45, 67])
        A("li", "Ask or call first. If there is no response, press on a finger tip, the shoulder muscle or the ridge "
                "above the eye.")
        A("li", "If a part cannot be tested, for example the eye is swollen shut or a breathing tube stops speech, "
                "write NT (not testable) for that part.")
        A("li", "Write each part separately, for example E3 V4 M5. Tell the doctor at once if any score falls.")
        n += 1
    A("h2", "Records to fill")
    for line in RECORDS[file]:
        A("li", line)
    A("h1", f"{n}. Training and incidents")
    A("li", "New staff are trained in this procedure when they join, and staff are trained again as part of "
            "continuing training. Staff who do triage are trained on the triage tool before they use it."
      if "3" in keep else
      "New staff are trained in this procedure when they join, and staff are trained again as part of "
      "continuing training.")
    A("li", "A mistake, harm or near miss linked to this procedure is reported through the hospital's incident "
            "system. The system does not punish the person who reports, keeps the report confidential, and is "
            "used to learn and to improve.")
    if "3" in keep:
        A("p", "Annexure A: print the official WHO Interagency Integrated Triage Tool charts from the WHO page in "
               "the references and attach them here.")

    rows = []
    for a, b in mapping:
        m = re.match(r"(\d+) (.*)", a)
        if m and m.group(1) in keep:
            rows.append((new_no[m.group(1)] + " " + m.group(2), b))
    if file == "SOP_AAC.2.f_transfer_referral.docx":
        rows.append((str(len(keep) + 2) + " Glasgow Coma Scale", "Glasgow Coma Scale: Do it this way (n.d.)"))
    cited = " ".join(b for _, b in rows) + " NABH (2022); WHO (2020)"
    A("h1", f"{n + 1}. References")
    wanted = {
        "Bharatiya Nagarik": "Nagarik", "Bharatiya Nyaya": "Nyaya", "Clinical Establishments (": "Clinical Establishments",
        "Directorate General": "DGAFMS", "Kulshrestha": "Kulshrestha", "(n.d.-a)": "MoHFW (n.d.", "(n.d.-b)": "MoHFW (n.d.",
        "Medico-legal care": "MoHFW (2014)", "Electronic health record": "MoHFW (2016)", "Good Samaritans": "Road Transport",
        "National Accreditation": "NABH", "Office of the Registrar": "Registrar General", "Katara": "Katara",
        "Paschim Banga": "Paschim", "Samira Kohli": "Samira", "SBAR": "Shahid", "incident reporting": "WHO (2020)",
        "Interagency": "triage", "Patient identification": "Collaborating",
    }
    if file == "SOP_AAC.2.f_transfer_referral.docx":
        A("li", "Glasgow Coma Scale: Do it this way [Assessment aid]. (n.d.). ",
          url="https://www.glasgowcomascale.org/gcs-aid/")
    cea = False
    for text, url in refs:
        mark = next((v for k, v in wanted.items() if k in text), None)
        assert mark, text
        if mark in cited or (mark == "triage" and "3" in keep):
            A("li", text, url=url)
            cea = cea or "Clinical Establishment" in text
    if cea:
        A("p", B.APPLIES)
    A("h2", "Which reference supports which section")
    table([["Section", "Reference"]] + [list(r) for r in rows] + [["Training and incidents",
          "NABH (2022); WHO (2020)"]], [60, 105])
    E.disclaimer(A)
    A("h1", "Fill once before use")
    table([["Item", "Our hospital's details"]] + [[x, ""] for x in fill], [90, 75])
    doc.save(OUT / "sops" / file)
