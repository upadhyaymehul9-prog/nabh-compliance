# -*- coding: utf-8 -*-
"""SHCO AAC.2 sample set (policy, SOP, record) in plain English.

SAMPLE ONLY, for Mk's review. Writes next to this script, never into
policies/build/masters, so no bulk upload can pick these files up.
All three files are built on the current AAC.2 policy master, so they share
one set of styles and one footer.
"""
import copy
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
REF_CEA = ("The Clinical Establishments (Registration and Regulation) Act, No. 23 of 2010, § 12(2) (India). ",
           "https://www.indiacode.nic.in/bitstream/123456789/2048/1/201023.pdf")
REF_KATARA = ("Parmanand Katara v. Union of India, (1989) 4 SCC 286 (India).", None)
REF_WHO = ("World Health Organization Collaborating Centre for Patient Safety Solutions. (2007, May). "
           "Patient identification (Patient Safety Solutions, Vol. 1, Solution 2). World Health Organization. ",
           "https://www.who.int/teams/integrated-health-services/patient-safety/research/patient-safety-solutions")
REF_DPDP = ("The Digital Personal Data Protection Act, No. 22 of 2023 (India).", None)
# APA reference lists are alphabetical; a leading "The" is ignored when sorting.
REFS = [REF_CEA, REF_DPDP, REF_NABH, REF_KATARA, REF_WHO]

APPLIES = ("The Clinical Establishments Act applies only in the States and Union Territories that have "
           "adopted it. Some States have their own law. Check which law applies to " + H + ".")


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


# ==================================================================== SOP ===
# -------------------------------------------------- cited-only content ---
def n(code, page):
    return f"(NABH, 2022, {code}, p. {page})"


CEA = "(Clinical Establishments Act, 2010, § 12(2))"
CEA_DEF = "(Clinical Establishments Act, 2010, § 2)"
KAT = "(Parmanand Katara v. Union of India, 1989)"
WHO_ID = "(WHO Collaborating Centre for Patient Safety Solutions, 2007)"
WHO_TR = "(WHO, n.d.)"
BNSS = "(Bharatiya Nagarik Suraksha Sanhita, 2023, § 397)"
GS = "(Ministry of Road Transport and Highways, 2020)"
SK = "(Samira Kohli v. Dr. Prabha Manchanda, 2008)"

REF_NABH = ("National Accreditation Board for Hospitals and Healthcare Providers [NABH]. (2022). "
            "NABH accreditation standards for small healthcare organizations (3rd ed.).", None)
REF_BNSS = ("The Bharatiya Nagarik Suraksha Sanhita, No. 46 of 2023, § 397 (India).", None)
REF_GS = ("Ministry of Road Transport and Highways. (2020, October 1). Rules published for protection of "
          "Good Samaritans. Press Information Bureau. ", "https://pib.gov.in/PressReleasePage.aspx?PRID=1660551")
REF_SK = ("Samira Kohli v. Dr. Prabha Manchanda, (2008) 2 SCC 1 (India). ", "https://api.sci.gov.in/jonew/judis/30116.pdf")
REF_WHO_TR = ("World Health Organization. (n.d.). Interagency Integrated Triage Tool. ", "https://www.who.int/tools/triage")
# alphabetical, ignoring a leading "The"
REFS = [REF_BNSS, REF_CEA, REF_GS, REF_NABH, REF_KATARA, REF_SK, REF_WHO_TR, REF_WHO]

OWN = "Our hospital's method:  " + BLANK + BLANK + BLANK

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
        "We have a set way of registering and admitting patients " + n("AAC.2.a", 50) + ".",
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
        "We have a method for managing patients when no bed is available " + n("AAC.2.d", 50) + ".",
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
        "We state who may give consent when the patient cannot decide " + n("PRE.3.c", 88) + ".",
    ], True),
    ("Death on arrival", [
        "A set method is followed when a person is already dead on reaching us, or dies very soon after "
        "reaching us " + n("COP.2.g", 62) + ".",
    ], True),
    ("Training and incidents", [
        "New staff receive induction training " + n("HRM.2.a", 123) + ".",
        "Training on how to check a patient's identity is part of induction and continuing training "
        + WHO_ID + ".",
        "Incidents are managed through an incident management system " + n("PSQ.5.a", 104) + ".",
    ], False),
]

NOTE = ("NABH means the National Accreditation Board for Hospitals and Healthcare Providers. Statements about "
        "what to do carry their source. Lines beginning \"Our hospital's method\" are "
        "left blank on purpose: write your own method there before approval.")


def topics(doc, kit, put):
    for i, (title, lines, own) in enumerate(TOPICS, 1):
        put(kit.make("h2", f"2.{i} {title}"))
        for line in lines:
            put(kit.make("li", line))
        if own:
            put(kit.make("p", OWN))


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
    A("p", "* The standard asks for written guidance (NABH, 2022, p. 5).")

    A("h1", "4. References")
    for t_, u in REFS:
        A("li", t_, url=u)
    A("p", APPLIES)
    A("h1", "Disclaimer")
    for d in DISCLAIMER:
        A("p", d)
    doc.save(HERE / "SHCO AAC.2 Policy sample.docx")


# ==================================================================== SOP ===
def build_sop():
    doc, kit = shell("«AAC/SOP/02A»", "SOP: Registration and Admission")
    A = lambda kind, t="", **k: add(doc, kit.make(kind, t, **k))

    def step(title, lines, own=True):
        A("h2", title)
        for line in lines:
            A("li", line)
        if own:
            grid(doc, [["Our hospital's method", ""], ["Who does it", ""], ["Time limit", ""]], [45, 120],
                 bold_first_col=True)
            tb = doc.tables[-1]
            Paragraph(tb._tbl.getprevious(), doc._body).paragraph_format.keep_with_next = True
            for r in tb.rows[:-1]:
                for c in r.cells:
                    c.paragraphs[0].paragraph_format.keep_with_next = True
            add(doc, kit.make("p", ""))

    def pick(name):
        return next(lines for t, lines, _ in TOPICS if t == name)

    A("title", "Standard Operating Procedure: Registration and Admission of Patients")
    A("title", H)
    A("p", "NABH SHCO codes: AAC.2.a, AAC.2.b and AAC.2.c")
    grid(doc, control_rows("«AAC/SOP/02A»"), [45, 120], bold_first_col=True)
    A("p", NOTE)

    A("h1", "1. Purpose")
    A("li", "To describe how patients are registered, given a unique number and admitted "
      + n("AAC.2.a–c", 50) + ".")

    A("h1", "2. Procedure")
    step("2.1 Look for an emergency first", pick("Emergency comes first") + [
        "Red signs in the WHO tool for ages 12 and over include: not responding, noisy breathing (stridor), "
        "difficulty in breathing or blue lips or tongue, heavy bleeding, active fits, snake bite and poisoning. "
        "Acute chest or abdominal pain over age 50 is also red " + WHO_TR + ".",
        "Red signs for children under 12 include: not responding, stridor, difficulty in breathing, heavy "
        "bleeding, cold hands and feet, active fits, snake bite, poisoning and any baby under 8 days old "
        + WHO_TR + ".",
        "These are only some of the signs. Triage is done with the full WHO chart or the chart our hospital "
        "has adopted " + n("COP.2.c", 61) + ".",
    ])
    step("2.2 Identify the patient", pick("Identifying the patient"))
    step("2.3 Respect the person who brought an accident victim",
         pick("People who bring road accident victims (Good Samaritans)"), own=False)
    step("2.4 Register and give the unique number",
         pick("Registering and admitting") + pick("Unique identification number") + [
             "Patient information is kept confidential " + n("PRE.2.d", 86) + ".",
         ])
    step("2.5 Explain costs", [
        "The price list is available to patients " + n("PRE.5.b", 89) + ".",
        "Expected costs are explained to the patient and family " + n("PRE.5.c", 89) + ", in a language they "
        "understand " + n("PRE.4.a", 88) + ".",
    ])
    step("2.6 Check that we can provide the service", pick("Accepting a patient"))
    step("2.7 Admit, or manage when no bed is free", pick("When no bed is free") + [
        "Admission from the emergency area is written down " + n("COP.2.e", 62) + ".",
        "A standard handover is used when a patient moves between departments " + n("AAC.7.c", 54) + ".",
    ])
    step("2.8 Medico-legal cases and victims of certain crimes",
         pick("Medico-legal cases and victims of certain crimes"))

    A("h1", "3. Training and incidents")
    for line in pick("Training and incidents"):
        A("li", line)

    A("h1", "4. References")
    for t, u in [REF_BNSS, REF_CEA, REF_GS, REF_NABH, REF_KATARA, REF_WHO_TR, REF_WHO]:
        A("li", t, url=u)
    A("p", APPLIES)
    A("h1", "Disclaimer")
    for d in DISCLAIMER:
        A("p", d)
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
    LI("Patient information is kept confidential " + n("PRE.2.d", 86) + ".")
    cols = ["Date and time", "Unique ID No.", "Patient name", "Age / Sex", "Two details checked",
            "Visit type", "Admitted (Yes / No)", "Ward / bed", "Entry by"]

    br = add(doc, kit.make("h1", "Log sheet"))
    Paragraph(br, doc._body).paragraph_format.page_break_before = True
    P("Month and year: " + BLANK + "      Sheet No.: " + BLANK)
    head = cols
    note = ["WORKED EXAMPLE, FOR TRAINING ONLY. This is not a real patient."] + [""] * 8
    example = ["14-02-2026, 10:05", "SH-000142", "Example Patient A", "52 y / F", "Name and date of birth",
               "In-patient", "Yes", "General ward / Bed 4", "XY"]
    rows = [head, note, example] + [[""] * 9 for _ in range(12)]
    t = grid(doc, rows, [26, 24, 38, 16, 32, 24, 22, 46, 22], bold_first_row=True,
             fill_rows={0: "D9E2F3", 1: "FFF2CC", 2: "FFF2CC"})
    m = t.rows[1].cells[0].merge(t.rows[1].cells[8])
    for extra in m.paragraphs[1:]:
        if not extra.text:
            extra._p.getparent().remove(extra._p)
    trh = OxmlElement("w:tblHeader")
    t.rows[0]._tr.get_or_add_trPr().append(trh)
    P("Checked by: " + BLANK + "   Date: " + BLANK)

    H1("References")
    for t_, u in [REF_NABH, REF_WHO]:
        LI(t_, url=u)
    doc.save(HERE / "SHCO AAC.2 Record sample.docx")


if __name__ == "__main__":
    build_policy()
    build_sop()
    build_record()
    print("built")
