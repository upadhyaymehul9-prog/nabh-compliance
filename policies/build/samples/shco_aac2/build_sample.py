# -*- coding: utf-8 -*-
"""SHCO AAC.2 sample set (policy, SOP, record) in plain English.

SAMPLE ONLY, for Mk's review. Writes next to this script, never into
policies/build/masters, so no bulk upload can pick these files up.
All three files are built on the current AAC.2 policy master, so they share
one set of styles and one footer.
"""
import copy
import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt
from docx.table import Table
from docx.text.paragraph import Paragraph

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1] / "masters" / "AAC.2_v2_master.docx"
H = "«Hospital Name»"
BLANK = "«________»"

# ------------------------------------------------------------ references ---
REF_NABH = ("National Accreditation Board for Hospitals and Healthcare Providers. (2022). "
            "NABH accreditation standards for small healthcare organizations (3rd ed.).", None)
REF_CEA = ("The Clinical Establishments (Registration and Regulation) Act, No. 23 of 2010, §§ 2(d), 2(o), 12(2) (India). "
           "[Section 12(2): page 8; meanings in section 2: pages 4 and 5.] ",
           "https://clinicalestablishments.mohfw.gov.in/sites/default/files/2023-07/Act%202010-23.pdf#page=8")
REF_KATARA = ("Parmanand Katara v. Union of India, (1989) 4 SCC 286 (India). ",
              "https://indiankanoon.org/doc/498126/")
REF_WHO = ("World Health Organization Collaborating Centre for Patient Safety Solutions. (2007, May). "
           "Patient identification (Patient Safety Solutions, Vol. 1, Solution 2). World Health Organization. ",
           "https://cdn.who.int/media/docs/default-source/patient-safety/patient-safety-solutions/"
           "ps-solution2-patient-identification.pdf?sfvrsn=ff81d7f9_6")
REF_DPDP = ("The Digital Personal Data Protection Act, No. 22 of 2023 (India).", None)
# APA reference lists are alphabetical; a leading "The" is ignored when sorting.
REFS = [REF_CEA, REF_DPDP, REF_NABH, REF_KATARA, REF_WHO]

APPLIES = ("The Clinical Establishments Act, and the hospital standards made under it, apply only in the "
           "States and Union Territories that have adopted it. Some States have their own law. Check which law applies to " + H + ".")


def link(par, url):
    rid = par.part.relate_to(url, RT.HYPERLINK, is_external=True)
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), rid)
    r = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    c = OxmlElement("w:color")
    c.set(qn("w:val"), "0563C1")
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rpr.append(c)
    rpr.append(u)
    r.append(rpr)
    t = OxmlElement("w:t")
    t.text = url
    r.append(t)
    h.append(r)
    par._p.append(h)


# ---------------------------------------------------------------- helpers ---
class Kit:
    """Paragraph templates copied from the policy master."""

    def __init__(self, doc):
        self.doc = doc
        ps = doc.paragraphs
        self.t = {}
        for p in ps:
            s = p.style.name if p.style is not None else ""
            if s == "Heading 1":
                self.t.setdefault("h1", copy.deepcopy(p._p))
            elif s == "Heading 2":
                self.t.setdefault("h2", copy.deepcopy(p._p))
            elif s == "List Paragraph":
                self.t.setdefault("li", copy.deepcopy(p._p))
        i = next(k for k, p in enumerate(ps) if p.text.startswith("1. Purpose"))
        self.t["p"] = copy.deepcopy(ps[i + 1]._p)
        self.t["title"] = copy.deepcopy(ps[0]._p)

    def make(self, kind, text="", url=None, bold_lead=None):
        el = copy.deepcopy(self.t[kind])
        par = Paragraph(el, self.doc._body)
        runs = el.findall(qn("w:r"))
        rpr = runs[0].find(qn("w:rPr")) if runs else None
        for child in list(el):
            if child.tag != qn("w:pPr"):
                el.remove(child)

        def run(txt, bold=False):
            r = par.add_run(txt)
            if rpr is not None:
                r._r.insert(0, copy.deepcopy(rpr))
            if bold:
                r.bold = True

        text = re.sub(r" +(?=[.,;])", "", text)
        if bold_lead:
            run(bold_lead, True)
        if text:
            run(text)
        if url:
            link(par, url)
        return el


def set_cell(cell, text, bold=False):
    paras = cell.paragraphs
    first = paras[0]
    rpr = None
    if first.runs:
        rpr = copy.deepcopy(first.runs[0]._r.find(qn("w:rPr")))
    for p in paras[1:]:
        p._p.getparent().remove(p._p)
    for child in list(first._p):
        if child.tag != qn("w:pPr"):
            first._p.remove(child)
    r = first.add_run(text)
    if rpr is not None:
        r._r.insert(0, rpr)
    if bold:
        r.bold = True


def replace_section(doc, heading_start, elements):
    """Replace everything between a Heading 1 and the next Heading 1."""
    ps = doc.paragraphs
    head = next(p for p in ps if p.style is not None and p.style.name == "Heading 1" and p.text.startswith(heading_start))
    node = head._p.getnext()
    while node is not None:
        if node.tag == qn("w:sectPr"):
            break
        if node.tag == qn("w:p") and getattr(Paragraph(node, doc._body).style, "name", "") == "Heading 1":
            break
        nxt = node.getnext()
        node.getparent().remove(node)
        node = nxt
    anchor = head._p
    for el in elements:
        anchor.addnext(el)
        anchor = el
    return head


def footer_text(doc, old_no, new_no, old_title, new_title):
    for s in doc.sections:
        for p in s.footer.paragraphs:
            for t in p._p.iter(qn("w:t")):
                if t.text:
                    t.text = t.text.replace(old_no, new_no).replace(old_title, new_title)


def a4(section, landscape=False):
    w, h = Mm(210), Mm(297)
    if landscape:
        section.orientation = WD_ORIENT.LANDSCAPE
        section.page_width, section.page_height = h, w
    else:
        section.page_width, section.page_height = w, h


# =================================================== shared new-file shell ===
def shell(doc_no, title, landscape=False):
    doc = Document(BASE)
    kit = Kit(doc)
    body = doc.element.body
    for child in list(body):
        if child.tag != qn("w:sectPr"):
            body.remove(child)
    footer_text(doc, "«AAC/POL/02»", doc_no, "Policy on Registration, Admission and Transfer", title)
    a4(doc.sections[0], landscape)
    return doc, kit


def add(doc, el):
    doc.element.body.find(qn("w:sectPr")).addprevious(el)
    return el


def grid(doc, rows, widths, bold_first_row=False, fill_rows=None, bold_first_col=False):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement("w:" + edge)
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), "4")
        e.set(qn("w:color"), "808080")
        borders.append(e)
    t._tbl.tblPr.append(borders)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for gc, w in zip(t._tbl.tblGrid.findall(qn("w:gridCol")), widths):
        gc.set(qn("w:w"), str(int(Mm(w) / 635)))
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.rows[i].cells[j]
            c.width = Mm(widths[j])
            c.text = ""
            r = c.paragraphs[0].add_run(val)
            r.font.size = Pt(10)
            if (bold_first_row and i == 0) or (bold_first_col and j == 0):
                r.bold = True
            fill = (fill_rows or {}).get(i)
            if fill:
                shd = OxmlElement("w:shd")
                shd.set(qn("w:val"), "clear")
                shd.set(qn("w:color"), "auto")
                shd.set(qn("w:fill"), fill)
                c._tc.get_or_add_tcPr().append(shd)
    return t


def box(doc, kit, heading, text, width=165):
    t = grid(doc, [[heading]], [width], fill_rows={0: "EAF1FB"})
    c = t.rows[0].cells[0]
    c.paragraphs[0].runs[0].bold = True
    p = c.add_paragraph()
    p.add_run(text).font.size = Pt(10)
    add(doc, kit.make("p", ""))


# ----------------------------------------------------------- shared text ---
# -------------------------------------------------- cited-only content ---
def n(code, page):
    return ""


CEA = CEA_DEF = KAT = WHO_ID = WHO_TR = BNSS = GS = SK = ""

REF_NABH = ("National Accreditation Board for Hospitals and Healthcare Providers [NABH]. (2022). "
            "NABH accreditation standards for small healthcare organizations (3rd ed.).", None)
REF_BNSS = ("The Bharatiya Nagarik Suraksha Sanhita, No. 46 of 2023, § 397 (India). [Section 397: page 141.] ",
            "https://indiacode.gov.in/server/api/core/bitstreams/73f93470-5f6a-4f0f-bc23-1309e32b9554/content#page=141")
REF_GS = ("Ministry of Road Transport and Highways. (2020, October 1). Rules published for protection of "
          "Good Samaritans. Press Information Bureau. ", "https://pib.gov.in/PressReleasePage.aspx?PRID=1660551")
REF_SK = ("Samira Kohli v. Dr. Prabha Manchanda, (2008) 2 SCC 1 (India). ", "https://api.sci.gov.in/jonew/judis/30116.pdf")
REF_WHO_TR = ("World Health Organization. (n.d.). Interagency Integrated Triage Tool. ", "https://www.who.int/tools/triage")
REF_KUL = ("Kulshrestha, A., & Singh, J. (2016). Inter-hospital and intra-hospital patient transfer: Recent "
           "concepts. Indian Journal of Anaesthesia, 60(7), 451–457. ", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4966347/")
REF_BNS = ("The Bharatiya Nyaya Sanhita, No. 45 of 2023, §§ 27, 30 (India). "
           "[Section 27: page 26; section 30: page 27.] ",
           "https://indiacode.gov.in/server/api/core/bitstreams/8007a80e-259b-429d-9ca4-1a2f474b5000/content#page=26")
REF_AFMS = ("Directorate General Armed Forces Medical Services. (n.d.). Medicolegal issues: Guidelines to medical "
            "officers. Government of India. ", "https://qi.nhsrcindia.org/sites/default/files/medico_legal.pdf")
REF_MCCD = ("Office of the Registrar General, India. (2012). Physicians' manual on medical certification of cause "
            "of death (5th ed.). Ministry of Home Affairs. ",
            "https://www.crstn.org/birth_death_tn/AboutUs/Physician_Manual_MCCD.pdf")
REF_PB = ("Paschim Banga Khet Mazdoor Samity v. State of West Bengal, (1996) 4 SCC 37 (India). ",
          "https://api.sci.gov.in/jonew/judis/15597.pdf")
REF_CEA_H1 = ("Ministry of Health and Family Welfare. (n.d.-a). Clinical Establishment Act standards for hospital "
              "(Level 1A & 1B) (Standard No. CEA/Hospital-001). Government of India. ",
              "https://clinicalestablishments.mohfw.gov.in/sites/default/files/2022-06/147.pdf")
REF_CEA_H2 = ("Ministry of Health and Family Welfare. (n.d.-b). Clinical Establishment Act standards for hospital "
              "(Level 2) (Standard No. CEA/Hospital-002). Government of India. ",
              "https://clinicalestablishments.mohfw.gov.in/sites/default/files/2022-06/885.pdf")
# alphabetical, ignoring a leading "The"
REFS = [REF_BNSS, REF_BNS, REF_CEA, REF_AFMS, REF_KUL, REF_CEA_H1, REF_CEA_H2, REF_GS, REF_NABH, REF_MCCD, REF_KATARA, REF_PB, REF_SK, REF_WHO_TR, REF_WHO]


# (code, page, plain heading, [lines], blank for hospital method?)
TOPICS = [
    ("Emergency comes first", [
        "We give the examination and treatment needed to stabilise any person who comes or is brought with an "
        "emergency medical condition, using the staff and facilities we have " + CEA + ".",
        "An emergency medical condition means sudden, serious symptoms, including severe pain, where delay in "
        "medical care could put health, body functions or an organ in serious danger " + CEA_DEF + ".",
        "Saving life comes before legal formalities " + KAT + ".",
        "Emergency care follows the law and our written guidance " + n("COP.2.b", 61) + ".",
    ], False),
    ("Registering and admitting", [
        "We register every patient who visits the hospital.",
        "If we do not have the service that is needed, we guide the patient to the nearest suitable hospital.",
        "We explain the patient's rights and duties, the expected cost and the insurance services.",
        "Qualified or trained staff do the first assessment.",
        "A registered doctor decides whether the patient needs out-patient treatment, admission or referral.",
        "At admission, we take general consent.",
        "We keep the medical record safe and private.",
    ], True),
    ("Identifying the patient", [
        "Staff check the patient's identity and match the right patient with the right care before care is "
        "given " + WHO_ID + ".",
        "At least two details are used, for example name and date of birth. The room number is never one of "
        "them " + WHO_ID + ".",
        "We have a clear method for a patient who has no identification, and for telling apart patients with "
        "the same name " + WHO_ID + ".",
        "We use a method that does not depend on speaking for a patient who is unconscious or confused "
        + WHO_ID + ".",
        "Patients are encouraged to take part in checking their identity " + WHO_ID + ".",
    ], True),
    ("Unique identification number", [
        "A unique identification number is created when registration is complete " + n("AAC.2.b", 50) + ".",
    ], True),
    ("Accepting a patient", [
        "We accept a patient only if we can provide the service that the patient needs " + n("AAC.2.c", 50) + ".",
        "In an emergency, we first give the treatment needed to stabilise the patient " + CEA + ".",
    ], False),
    ("When no bed is free", [
        "When no bed is free, we refer the patient to another hospital.",
        "We send the clinical information or notes with the patient.",
        "We arrange safe transport for the patient.",
        "We speak with the receiving hospital before we move the patient.",
        "We write the date, time and the place where we sent the patient.",
        "In an emergency, we first give the treatment needed to stabilise the patient.",
    ], True),
    ("Who is seen first", [
        "Access to our services is given in order of the patient's medical need " + n("AAC.2.e", 51) + ".",
        "In the emergency area, a triage system guides how care is started " + n("COP.2.c", 61) + ".",
        "Triage means sorting patients by how urgently they need care " + WHO_TR + ".",
        "The WHO tool uses three colours: red means see immediately, yellow means see soon, and green means "
        "the patient can wait " + WHO_TR + ".",
        "Patients waiting in the emergency area are checked again for any change in their condition "
        + n("COP.2.d", 62) + ".",
    ], True),
    ("Transfer in, transfer out and referral", [
        "Patients coming in from, going out to, or referred to another hospital are handled properly "
        + n("AAC.2.f", 51) + ".",
        "Admission, discharge home and transfer from the emergency area are written down, and a discharge note "
        "is given to the patient " + n("COP.2.e", 62) + ".",
        "At least two details are used to check identity when a patient is moved to another hospital "
        + WHO_ID + ".",
    ], True),
    ("Medico-legal cases and victims of certain crimes", [
        "Medico-legal cases are managed according to the law and our written guidance " + n("COP.2.b", 61) + ".",
        "For victims of rape and certain other sexual offences, acid attack, and certain offences against "
        "children listed in the law, we give first aid or medical treatment immediately and free of cost "
        + BNSS + ".",
        "We inform the police of such an incident immediately " + BNSS + ".",
    ], True),
    ("People who bring road accident victims (Good Samaritans)", [
        "No one may force a Good Samaritan to give their name, identity, address or other personal details. "
        "They may give them if they wish " + GS + ".",
        "A Good Samaritan is treated with respect and without discrimination " + GS + ".",
        "A charter of Good Samaritan rights is displayed at the entrance or another clearly visible place, and "
        "on the hospital website, in Hindi, English and the local language " + GS + ".",
    ], False),
    ("Language, privacy, costs and refusal", [
        "Patients and families are given education in a language and format they understand "
        + n("PRE.4.a", 88) + ".",
        "Patient information is kept confidential " + n("PRE.2.d", 86) + ".",
        "The patient decides what information about their care is given to them and to their family "
        + n("PRE.2.l", 87) + ".",
        "The price list is available to patients " + n("PRE.5.b", 89) + ", and expected costs are explained "
        + n("PRE.5.c", 89) + ".",
        "A patient has the right to refuse treatment " + n("PRE.2.e", 86) + ".",
        "A patient is told how to make a complaint " + n("PRE.2.h", 87) + ".",
    ], False),
    ("Consent", [
        "Consent must be real and valid: the patient is able to decide, and agrees freely " + SK + ".",
        "Informed consent is taken before blood transfusion, anaesthesia, surgery, research and other invasive "
        "or high-risk treatment " + n("PRE.2.g", 87) + ".",
        "It is taken by the person who will do the procedure " + n("PRE.3.d", 88) + ".",
        "If the patient cannot decide, informed consent is taken from the next of kin or the legal guardian.",
        "For a child under 12 years, or a person of unsound mind, the guardian or the person in lawful charge "
        "gives consent.",
        "In an emergency, if the patient cannot give consent and no guardian can be reached in time, the doctor "
        "may treat the patient in good faith for the patient's benefit.",
    ], True),
    ("Death on arrival", [
        "A doctor examines the person and declares death.",
        "A person who is brought dead is treated as a medico-legal case, and the police are informed in writing.",
        "We do not write a cause of death for a person who was brought dead.",
        "The body is not handed over directly to relatives. It is handed to the police, or released with the "
        "police's written clearance, and a handing-over certificate is taken.",
        "If a patient dies after we have started treatment, the attending doctor completes the cause of death "
        "certificate. In violent or other medico-legal deaths, the police are informed and the cause is decided "
        "through the legal process.",
        "The death is reported to the Registrar of Births and Deaths.",
    ], False),
    ("Training and incidents", [
        "New staff receive induction training " + n("HRM.2.a", 123) + ".",
        "Training on how to check a patient's identity is part of induction and continuing training "
        + WHO_ID + ".",
        "Incidents are managed through an incident management system " + n("PSQ.5.a", 104) + ".",
    ], False),
]

NOTE = "The references for this document are listed at the end."


def topics(doc, kit, put):
    for i, (title, lines, own) in enumerate(TOPICS, 1):
        put(kit.make("h2", f"2.{i} {title}"))
        for line in lines:
            put(kit.make("li", line))


def control_rows(doc_no):
    return [
        ["Document No.", doc_no], ["Version", "2.0"], ["Date of implementation", BLANK],
        ["Review due", BLANK],
        ["Prepared by", "Name and designation: " + BLANK + "   Signature: " + BLANK],
        ["Reviewed by", "Name and designation: " + BLANK + "   Signature: " + BLANK],
        ["Approved by", "Name and designation: " + BLANK + "   Signature: " + BLANK],
    ]


DISCLAIMER = [
    "This is a template for " + H + ". Fill every blank and get it approved before use.",
    "It is not legal advice. Ask a lawyer how each law applies in your State.",
    "It is not issued or approved by NABH, the World Health Organization or any government body. Rights in "
    "the NABH standards remain with NABH.",
]


# ================================================================= POLICY ===
def build_policy():
    doc, kit = shell("«AAC/POL/02»", "Policy on Registration, Admission and Transfer")
    A = lambda kind, t="", **k: add(doc, kit.make(kind, t, **k))
    A("title", "Policy on Registration, Admission and Transfer")
    A("title", H)
    A("p", "NABH SHCO standard AAC.2")
    grid(doc, control_rows("«AAC/POL/02»"), [45, 120], bold_first_col=True)
    A("p", NOTE)

    A("h1", "1. Purpose and scope")
    A("li", "To set out how " + H + " registers, admits and transfers patients " + n("AAC.2", 50) + ".")
    A("h1", "2. Policy")
    topics(doc, kit, lambda el: add(doc, el))

    A("h1", "3. NABH requirements covered")
    t = grid(doc, [
        ["Code", "Level", "What it asks (in our words)", "Section"],
        ["AAC.2.a", "Commitment*", "A set way to register and admit", "2.2"],
        ["AAC.2.b", "CORE", "One unique number after registration", "2.4"],
        ["AAC.2.c", "Commitment", "Accept only if we can provide the service", "2.5"],
        ["AAC.2.d", "Commitment*", "A method for when beds are full", "2.6"],
        ["AAC.2.e", "Achievement*", "Order of service by medical need", "2.7"],
        ["AAC.2.f", "Commitment*", "Proper transfer and referral", "2.8"],
    ], [20, 28, 87, 30], bold_first_row=True, fill_rows={0: "D9E2F3"})
    A("p", "* The standard asks for written guidance.")

    A("h1", "4. References")
    for t_, u in REFS:
        A("li", t_, url=u)
    A("p", APPLIES)
    A("h1", "Disclaimer")
    for d in DISCLAIMER:
        A("p", d)
    doc.save(HERE / "SHCO AAC.2 Policy sample.docx")


REF_EHR = ("Ministry of Health and Family Welfare. (2016). Electronic health record (EHR) standards for India. "
           "Government of India. ", "https://esanjeevani.mohfw.gov.in/assets/guidelines/ehr_guidlines.pdf")
REF_SV = ("Ministry of Health and Family Welfare. (2014). Guidelines and protocols: Medico-legal care for "
          "survivors/victims of sexual violence. Government of India. ",
          "https://platform.who.int/docs/default-source/mca-documents/policy-documents/guideline/IND-GBV-19-01-GUIDELINE-2014-eng-MLC-for-Survivors-of-sexual-ViOlence.pdf")
REF_SBAR = ("Shahid, S., & Thomas, S. (2018). Situation, Background, Assessment, Recommendation (SBAR) "
            "communication tool for handoff in health care: A narrative review. Safety in Health, 4, Article 7. ",
            "https://doi.org/10.1186/s40886-018-0073-1")
REF_INC = ("World Health Organization. (2020). Patient safety incident reporting and learning systems: "
           "Technical report and guidance. ", "https://www.who.int/publications/i/item/9789240010338")

# alphabetical, ignoring a leading "The"
SOP_REFS = [REF_BNSS, REF_BNS, REF_CEA, REF_AFMS, REF_KUL, REF_CEA_H1, REF_CEA_H2, REF_SV, REF_EHR, REF_GS, REF_NABH, REF_MCCD, REF_KATARA, REF_PB, REF_SBAR,
            REF_INC, REF_WHO_TR, REF_WHO]
SOP_REFS.insert(SOP_REFS.index(REF_SBAR), REF_SK)


# ==================================================================== SOP ===
def build_sop():
    doc, kit = shell("«AAC/SOP/02A»", "SOP: Registration and Admission")
    A = lambda kind, t="", **k: add(doc, kit.make(kind, t, **k))
    H1 = lambda t: A("h1", t)
    H2 = lambda t: A("h2", t)
    P = lambda t, **k: A("p", t, **k)
    LI = lambda t, **k: A("li", t, **k)

    def bullets(items):
        for i in items:
            LI(i)

    def steps(items):
        for i, s in enumerate(items, 1):
            P(f"{i}. {s}")

    def table(rows, widths, head=True):
        t = grid(doc, rows, widths, bold_first_row=head, bold_first_col=not head,
                 fill_rows={0: "D9E2F3"} if head else None)
        prev = t._tbl.getprevious()
        if prev is not None and prev.tag == qn("w:p"):
            Paragraph(prev, doc._body).paragraph_format.keep_with_next = True
        for r in t.rows:
            r._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        for r in t.rows[:-1]:
            for c in r.cells:
                c.paragraphs[0].paragraph_format.keep_with_next = True
        add(doc, kit.make("p", ""))
        return t

    A("title", "Standard Operating Procedure: Registration and Admission of Patients")
    A("title", H)
    P("NABH SHCO codes: AAC.2.a to AAC.2.f, with COP.2 for emergency patients")
    grid(doc, control_rows("«AAC/SOP/02A»"), [45, 120], bold_first_col=True)
    P("The references for this document are listed at the end. Fill Annexure B, on the last page, before "
      "approval.")

    H1("1. Purpose")
    P("This procedure explains how " + H + " receives a patient, finds out how urgent the problem is, identifies "
      "and registers the patient, admits the patient and, where needed, sends the patient safely to another "
      "hospital.")

    H1("2. Emergency comes first")
    P("Any person who comes, or is brought, with an emergency medical condition is examined and treated so "
      "that the condition is stabilised, using the staff and facilities we have. An emergency medical "
      "condition means sudden and serious symptoms, including severe pain, where delay in care could put the "
      "person's health, body functions or an organ in serious danger. For a pregnant woman this includes the "
      "health of the unborn child.")
    P("To stabilise means to give the treatment needed so that the condition is not likely to become much "
      "worse. Saving life comes before legal formalities.")

    H1("3. Triage system for the emergency area")
    P("Triage means sorting patients by how urgently they need care, so that the sickest are treated first "
      "even if they arrived later. " + H + " uses the Interagency Integrated Triage Tool. It was developed by "
      "the World Health Organization (WHO), the International Committee of the Red Cross and Médecins Sans "
      "Frontières. It has one chart for patients aged 12 years and over, one for children under 12, and a card "
      "that explains the high-risk signs.")
    H2("3.1 The three colours")
    table([["Colour", "Meaning", "Where the patient goes"],
           ["Red", "High urgency. See immediately.", "Resuscitation area, at once"],
           ["Yellow", "Medium urgency. See soon.", "Clinical treatment area"],
           ["Green", "Low urgency. Can wait.", "Waiting or low-urgency area"]], [25, 75, 65])
    H2("3.2 How to triage a patient")
    steps([
        "Choose the chart by age: 12 years and over, or under 12 years.",
        "Check the red signs on the chart first. If any red sign is present, the patient is red. Move the "
        "patient to the resuscitation area immediately and call the doctor.",
        "If there is no red sign, check the yellow signs on the chart. A patient with a yellow sign goes to "
        "the clinical treatment area.",
        "Check the vital signs. A patient with a high-risk vital sign, or one who worries the staff member, is "
        "moved to a higher level or reviewed at once by the supervising doctor.",
        "A patient with none of these is green and waits.",
    ])
    H2("3.3 Examples of red signs")
    bullets([
        "The patient does not respond.",
        "Noisy, harsh breathing (stridor).",
        "Serious difficulty in breathing, or blue lips or tongue.",
        "Heavy bleeding.",
        "A fit that is going on now.",
        "A baby less than 8 days old.",
    ])
    P("This is not the full list. Staff must use the official WHO chart, which is kept as Annexure A at the "
      "triage desk.")
    H2("3.4 High-risk vital signs for patients aged 12 years and over")
    table([["Vital sign", "High risk when"],
           ["Heart rate (per minute)", "below 60 or above 130"],
           ["Breathing rate (per minute)", "below 10 or above 30"],
           ["Temperature", "below 36 °C or above 39 °C"],
           ["Oxygen saturation (SpO2)", "below 92%"],
           ["AVPU (Alert, Voice, Pain, Unresponsive)", "anything other than Alert"]], [90, 75])
    P("Children have different limits for heart rate and breathing rate by age. Use the child chart.")
    H2("3.5 After triage")
    P("Patients waiting in the emergency area are checked again for any change in their condition. If the "
      "condition has become worse, triage is done again. Admission, discharge home and transfer from the "
      "emergency area are written down, and the patient is given a discharge note.")

    H1("4. Identifying the patient")
    P("Many errors in medicines, blood, tests and procedures happen because the patient was not correctly "
      "identified. " + H + " follows the WHO patient safety solution on patient identification.")
    steps([
        "Check the identity before any care is given. This is the duty of the health care worker.",
        "Use at least two details, for example name and date of birth. Never use the room number.",
        "Check again on admission and on transfer to another hospital or care setting.",
        "Ask the patient to take part in the check, and explain why it matters, while respecting privacy.",
        "Label blood and other sample containers in front of the patient.",
        "For a patient with no identification, and for patients with the same name, follow a clear written "
        "method.",
        "For a patient who is unconscious or confused, use a method that does not depend on speaking.",
    ])

    H1("5. Registration and the unique identification number")
    P("A unique identification number is created when registration is complete. It links all the records of "
      "one patient. " + H + " follows these points from the Electronic Health Record Standards for India.")
    bullets([
        "Each patient has a local number given by the hospital. A government photo identity card number may be "
        "recorded with it.",
        "If identity cannot be established, a temporary identifier is used. When identity is confirmed, the "
        "confirmed identifier replaces it and the temporary one is marked inactive.",
        "To find an earlier record, match name, address, date of birth or age, and gender.",
        "If one person has two records, they are merged. A wrong merge must be capable of being separated "
        "again.",
        "Patient information is kept confidential.",
    ])
    H2("5.1 Steps from registration to admission")
    steps([
        "Register every patient who visits the hospital.",
        "If the service needed is not available, guide the patient to the nearest suitable hospital.",
        "Explain the patient's rights and duties, the expected cost and the insurance services.",
        "Qualified or trained staff do the first assessment.",
        "A registered doctor decides: out-patient treatment, admission or referral.",
        "At admission, take general consent. It does not replace the separate informed consent needed for "
        "surgery, anaesthesia, blood transfusion and other high-risk treatment.",
        "Keep the medical record, on paper or in digital form, safe and private.",
    ])

    H1("6. Costs, language and accepting the patient")
    bullets([
        "The price list is available to patients, and the expected costs are explained to the patient and "
        "family in a language they understand.",
        H + " accepts a patient only if it can provide the service the patient needs.",
        "If it cannot, the patient is first stabilised in an emergency and then transferred as described in "
        "section 9.",
    ])

    H1("7. When no bed is free")
    steps([
        "In an emergency, first give the treatment needed to stabilise the patient.",
        "A doctor refers the patient to another hospital.",
        "Send the clinical information or notes with the patient.",
        "Arrange safe transport.",
        "Speak with the receiving hospital before moving the patient.",
        "Write the date, time and the place where the patient was sent.",
        "Move the patient as described in section 9 (decision, consent, talking to the receiving hospital, "
        "making the patient ready, escort and handover).",
    ])

    H1("8. Handover between staff and departments: the SBAR tool")
    P("A handover is the passing of a patient's information and care from one person to another. Mistakes in "
      "handover can harm patients. " + H + " uses SBAR, a structured communication tool recognised by WHO and "
      "other patient safety bodies. It is used between shifts, between departments and on the phone.")
    table([["Letter", "Stands for", "What you say"],
           ["S", "Situation", "Who the patient is and what is happening now."],
           ["B", "Background", "The history that matters for this problem."],
           ["A", "Assessment", "What you found and what you think the problem is."],
           ["R", "Recommendation", "What you think should be done, and by when."]], [18, 40, 107])

    H1("9. Transfer to another hospital")
    H2("9.1 Decision, consent and communication")
    steps([
        "A senior doctor decides on the transfer after weighing the benefit against the risk.",
        "The reason is explained and written informed consent is taken from the patient, or from the "
        "relatives when the patient cannot decide.",
        "Our hospital speaks directly with the receiving hospital and sends a written note of the clinical "
        "condition, treatment given, reason for transfer, mode of transport and timing.",
    ])
    H2("9.2 Making the patient ready")
    P("The patient is resuscitated and stabilised as far as possible without unnecessary delay.")
    table([["Check", "What is done"],
           ["Airway", "Secure the airway. Protect the neck where injury is possible."],
           ["Breathing", "Make breathing and oxygen as good as possible."],
           ["Circulation", "Keep two wide intravenous lines. Control bleeding and treat shock."],
           ["Disability", "Record the Glasgow Coma Scale before and during transfer."],
           ["Warmth", "Keep the patient warm."]], [35, 130])
    H2("9.3 Who goes with the patient")
    table([["Level", "Patient condition", "Who goes"],
           ["0", "Stable, ward-level care", "Usually no special escort"],
           ["1", "May become worse", "Paramedic or trained nurse"],
           ["2", "One organ failing, needs monitoring or treatment", "Trained and competent staff"],
           ["3", "Needs advanced breathing support, or two or more organs failing",
            "Competent doctor, nurse and paramedic"]], [18, 80, 67])
    H2("9.4 Ambulance and monitoring")
    P("A basic life-support ambulance is used when there is no threat to life, an advanced life-support "
      "ambulance when there is, and a mobile intensive care unit for the critically ill. Monitoring includes "
      "ECG, blood pressure, oxygen saturation and temperature, with carbon dioxide monitoring for ventilated "
      "patients.")
    H2("9.5 Record and handover")
    P("A standard transfer form records the patient's condition, reason for transfer, names and designations of "
      "the referring and receiving doctors, vital signs before leaving, events on the way and treatment given. "
      "Test reports go with the patient. The escort gives a spoken handover to the receiving doctor and nurse.")

    H1("10. Road accident helpers (Good Samaritans)")
    bullets([
        "No one may force a Good Samaritan to give their name, identity, address or other personal details. "
        "They may give them if they wish.",
        "They are treated with respect and without discrimination.",
        "A charter of their rights is displayed at the entrance or another clearly visible place, and on the "
        "website, in Hindi, English and the local language.",
    ])

    H1("11. Medico-legal cases")
    P("Medico-legal cases are managed according to the law and our written guidance.")
    H2("11.1 Survivors of sexual violence")
    steps([
        "Give first aid and medical treatment immediately and free of cost. This also applies to acid attack "
        "and to certain offences against children listed in the law.",
        "Inform the police of the incident immediately, as the law requires.",
        "Do not wait for a police request, and do not make a police complaint a condition for treatment.",
        "Explain and take consent for examination and for collecting evidence. A survivor above 12 years signs "
        "for herself or himself. For a child under 12, a parent or guardian consents.",
        "If examination or evidence collection is refused, record it. Treatment is never refused for this reason.",
        "Examine in complete privacy. Police are not allowed in the examination room.",
        "Try to provide a female doctor, but never delay care for this. A male doctor examines only with a "
        "female attendant present.",
        "Write the account in the survivor's own words. Do not do the two-finger test.",
    ])

    H1("12. Consent when the patient cannot decide")
    steps([
        "First check whether the patient can understand and decide. An adult who can decide gives consent "
        "personally.",
        "If the patient cannot decide, take informed consent from the next of kin or the legal guardian.",
        "For a child under 12 years, or a person of unsound mind, the guardian or the person in lawful charge "
        "gives consent.",
        "In an emergency, if the patient cannot give consent and no guardian can be reached in time, the doctor "
        "may act in good faith for the patient's benefit. This does not allow any act meant to cause death.",
    ])

    H1("13. Death on arrival")
    steps([
        "A doctor examines the person and declares death.",
        "Treat a person who is brought dead as a medico-legal case.",
        "Inform the police in writing, and make an entry in the medico-legal register.",
        "Do not write a cause of death. It is decided after the legal process, including post-mortem.",
        "Do not hand the body directly to relatives. Hand it to the police, or release it with the police's "
        "written clearance.",
        "Take a handing-over certificate. Give nothing to the police or relatives without a receipt.",
        "Report the death to the Registrar of Births and Deaths.",
    ])
    P("If a patient dies after we have started treatment, the attending doctor completes the cause of death "
      "certificate. In violent or other medico-legal deaths, inform the police; the cause is then decided "
      "through the legal process.")

    H1("14. Reporting incidents")
    P("An incident, such as a wrong identification or a harmful delay, is reported through the hospital's "
      "incident system. WHO guidance says a good reporting system does not punish the reporter, keeps "
      "information confidential, is analysed by people with the right knowledge, gives timely answers, looks "
      "at the system and not only the person, and leads to action.")
    P("Record at least: patient age and sex, time, place, type of incident, what caused it, what made it "
      "worse, what reduced the harm, the result, the action taken and the role of the person reporting.")

    H1("15. Training")
    P("New staff receive induction training. Training on checking a patient's identity is part of induction and "
      "of continuing training. Staff who do triage are trained on the WHO tool before they use it.")

    H1("16. Annexures")
    P("Annexure A: the official WHO Interagency Integrated Triage Tool charts and high-risk reference card. "
      "Download them from the WHO page given in the references, print them and attach them here.")

    P("Annexure B: our hospital's own details, on the last page.")

    H1("17. References")
    for t, u in SOP_REFS:
        LI(t, url=u)
    P(APPLIES)
    H2("Which reference supports which section")
    table([["Section", "Reference"],
           ["2 Emergency", "Clinical Establishments Act; Parmanand Katara"],
           ["3 Triage", "WHO triage tool; NABH COP.2"],
           ["4 Identification", "WHO Collaborating Centre (2007)"],
           ["5 Registration and admission", "NABH AAC.2; MoHFW (2016); MoHFW (n.d.-a, n.d.-b)"],
           ["6 Costs and acceptance", "NABH AAC.2, PRE.4, PRE.5; MoHFW (n.d.-a, n.d.-b)"],
           ["7 No free bed", "NABH AAC.2; MoHFW (n.d.-a, n.d.-b); Kulshrestha and Singh (2016); Paschim Banga (1996)"],
           ["8 SBAR", "Shahid and Thomas (2018)"],
           ["9 Transfer", "Kulshrestha and Singh (2016); Samira Kohli (2008); NABH AAC.2"],
           ["10 Good Samaritans", "Ministry of Road Transport and Highways (2020)"],
           ["11 Medico-legal", "Bharatiya Nagarik Suraksha Sanhita; MoHFW (2014); NABH COP.2"],
           ["12 Consent", "Bharatiya Nyaya Sanhita §§ 27, 30; MoHFW (n.d.-a, n.d.-b); Samira Kohli (2008)"],
           ["13 Death on arrival", "DGAFMS (n.d.); Registrar General (2012); NABH COP.2"],
           ["14 Incidents", "WHO (2020); NABH PSQ.5"],
           ["15 Training", "NABH HRM.2; WHO Collaborating Centre (2007)"]], [60, 105])

    H1("Disclaimer")
    for d in DISCLAIMER:
        P(d)
    add(doc, kit.make("h1", "Annexure B: Fill once before use"))
    table([["Item", "Our hospital's details"],
           ["Person in charge of registration and admission", ""],
           ["How our patient ID number looks", ""],
           ["Who decides when no bed is free", ""],
           ["Nearby referral hospitals and phone numbers", ""],
           ["Ambulance phone number", ""],
           ["Police station phone number", ""],
           ["Staff trained in triage", ""]], [75, 90])
    doc.save(HERE / "SHCO AAC.2 SOP sample.docx")


# ================================================================= RECORD ===
def build_record():
    doc, kit = shell("«AAC/REC/02-01»", "Registration and Admission Log", landscape=True)
    P = lambda t, **k: add(doc, kit.make("p", t, **k))
    LI = lambda t, **k: add(doc, kit.make("li", t, **k))
    H1 = lambda t: add(doc, kit.make("h1", t))

    add(doc, kit.make("title", "AAC.2 Record 01: Registration and Admission Log"))
    add(doc, kit.make("title", H))
    P("NABH SHCO codes: AAC.2.a, AAC.2.b and COP.2.e")
    H1("What this record shows")
    LI("Patients are registered and admitted by a set method " + n("AAC.2.a", 50) + ".")
    LI("A unique identification number is created at the end of registration " + n("AAC.2.b", 50) + ".")
    LI("Identity is checked with at least two details, never the room number " + WHO_ID + ".")
    LI("Admission from the emergency area is written down " + n("COP.2.e", 62) + ".")
    LI("General consent for admission is taken at the time of admission.")
    LI("Patient information is kept confidential " + n("PRE.2.d", 86) + ".")
    cols = ["Date and time", "Unique ID No.", "Patient name", "Age / Sex", "Two details checked",
            "Visit type", "Admitted (Yes / No)", "General consent (Yes / No)", "Ward / bed", "Entry by"]

    br = add(doc, kit.make("h1", "Log sheet"))
    P("Month and year: " + BLANK + "      Sheet No.: " + BLANK)
    head = cols
    note = ["WORKED EXAMPLE, FOR TRAINING ONLY. This is not a real patient."] + [""] * 9
    example = ["14-02-2026, 10:05", "SH-000142", "Example Patient A", "52 y / F", "Name and date of birth",
               "In-patient", "Yes", "Yes", "General ward / Bed 4", "XY"]
    rows = [head, note, example] + [[""] * 10 for _ in range(12)]
    t = grid(doc, rows, [24, 23, 34, 15, 28, 22, 21, 24, 40, 19], bold_first_row=True,
             fill_rows={0: "D9E2F3", 1: "FFF2CC", 2: "FFF2CC"})
    m = t.rows[1].cells[0].merge(t.rows[1].cells[9])
    for extra in m.paragraphs[1:]:
        if not extra.text:
            extra._p.getparent().remove(extra._p)
    trh = OxmlElement("w:tblHeader")
    t.rows[0]._tr.get_or_add_trPr().append(trh)
    P("Checked by: " + BLANK + "   Date: " + BLANK)

    H1("References")
    for t_, u in [REF_CEA_H1, REF_CEA_H2, REF_NABH, REF_WHO]:
        LI(t_, url=u)
    doc.save(HERE / "SHCO AAC.2 Record sample.docx")


if __name__ == "__main__":
    build_policy()
    build_sop()
    build_record()
    print("built")
