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
           "adopted it. Some States have their own law. Check which law applies to " + H + ". The Digital "
           "Personal Data Protection Act is being brought into force in stages.")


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


# ================================================================= POLICY ===
def build_policy():
    doc = Document(BASE)
    kit = Kit(doc)
    P = lambda t, **k: kit.make("p", t, **k)
    LI = lambda t, **k: kit.make("li", t, **k)
    H2 = lambda t: kit.make("h2", t)

    ctrl = doc.tables[0]
    for row in ctrl.rows:
        for c in row.cells:
            if "Patient Rights Officer" in c.text:
                set_cell(c, "«Registration In-Charge»  Name " + BLANK)

    replace_section(doc, "Statement of intent", [P(
        "Every person who comes to " + H + " for care should be correctly identified, treated in the right "
        "order and looked after safely. If we cannot give the care a person needs, we help that person reach "
        "a place that can. Nobody in an emergency is made to wait for paperwork or payment before treatment "
        "to save life begins.")])

    replace_section(doc, "1. Purpose", [P(
        "This policy explains how " + H + " registers and admits patients, gives each patient one hospital ID "
        "number, decides whether we can provide the care needed, manages a shortage of beds, decides who "
        "should be seen first, and sends patients to or receives them from other hospitals."),
        P("«Registration» means entering a person's details in our records. «Admission» means taking a person "
          "in for care in a ward or day-care bed on a doctor's advice.")])

    replace_section(doc, "2. Scope", [
        P("This policy applies to every place where patients arrive: the registration counter, the "
          "out-patient department (OPD), the emergency area, day care and the in-patient wards."),
        P("It must be followed by registration and front-office staff, nurses, doctors, the Medical "
          "Superintendent and the Quality Coordinator.")])

    replace_section(doc, "3. Policy standards", [
        LI("Every patient who comes for care is registered and receives one hospital ID number, which stays "
           "the same on every later visit."),
        LI("We admit a patient only when we are able to give the care that the patient needs."),
        LI("When no bed is free, we follow a planned set of steps, and we keep the patient and family informed."),
        LI("Patients with urgent medical problems are seen before others, even if they arrived later."),
        LI("A patient is moved to another hospital only after we have given the treatment needed to make the "
           "move as safe as possible, and after the other hospital has agreed to receive the patient.")])

    rules = [
        "In an emergency, start treatment to save life first. Never delay it for registration, identity "
        "papers, payment or a decision about admission.",
        "Do not finish a registration without giving a hospital ID number. Do not give a second number to a "
        "person who already has one.",
        "Do not admit a patient without a doctor's advice for admission.",
        "Do not admit a patient for care that we cannot provide.",
        "Do not move a patient to another hospital until that hospital has agreed to receive the patient.",
        "If you see any of these rules being broken, tell the «Registration In-Charge» or the «Medical "
        "Superintendent» during the same shift. Nobody will be punished for reporting honestly.",
    ]
    replace_section(doc, "4. Non-negotiable rules", [P(f"{i}. {r}") for i, r in enumerate(rules, 1)])

    replace_section(doc, "5. What we do", [
        H2("5.1 Registering and admitting patients"),
        P("Every patient who comes for care is registered. Staff record the «name, age or date of birth, sex, "
          "address, mobile number and a family contact person» in the «registration register or hospital "
          "software». Only the details needed for care, billing and legal duties are collected, and they are "
          "kept private (The Digital Personal Data Protection Act, 2023)."),
        P("Staff check who the person is by using at least two details, such as the full name together with "
          "the date of birth or mobile number. A bed number or room number is never used to identify a "
          "patient, because patients move between beds (World Health Organization Collaborating Centre for "
          "Patient Safety Solutions, 2007)."),
        P("If a patient cannot tell us who they are and nobody with them can, for example an unconscious "
          "person brought in after a road accident, staff register the patient with a temporary name such as "
          "«Unknown Male 1» with the date. Treatment starts at once. When the real identity is known, the "
          "record is corrected and the same hospital ID number is kept."),
        P("A patient is admitted only when a doctor advises admission. The admission record shows the "
          "admitting doctor, the date and time, the ward and bed, and the first (provisional) diagnosis. "
          "General consent for treatment is taken at this stage, and its meaning is explained in a language "
          "the patient or family understands. Consent for operations and other procedures is taken separately."),
        P("Registration is open «during OPD hours». Emergency registration and admission are available "
          "«24 hours a day»."),
        H2("5.2 One hospital ID number for each patient"),
        P("At the end of the first registration, the patient receives a hospital ID number «issued by the "
          "software or taken in serial order from the register». The same number is written on every case "
          "paper, request form, report and bill, on this visit and on all later visits."),
        P("Before creating a new number, staff search by name, date of birth and mobile number to find out "
          "whether the person already has one. Two numbers for one person split the medical history, so a "
          "doctor may miss an allergy or an earlier result. The «Registration In-Charge» checks for duplicate "
          "numbers «once a month»."),
        H2("5.3 Checking that we can give the care needed"),
        P("Before admitting a patient, the doctor on duty checks that " + H + " is able to treat that patient. "
          "This means we have a suitably qualified doctor, the tests that may be needed, and the equipment "
          "and medicines for the treatment."),
        P("If any of these is missing, the doctor explains this to the patient and family and helps them "
          "reach a hospital that can give the care. Staff record the reason for not admitting and where the "
          "patient was advised to go."),
        P("In an emergency, life-saving treatment starts first and is never delayed by this check. We give "
          "the examination and treatment needed to stabilise the patient, using the staff and facilities we "
          "have, before any move to another hospital (Clinical Establishments Act, 2010, § 12(2); Parmanand "
          "Katara v. Union of India, 1989). «Stabilise» means to treat the patient so that the condition is "
          "not likely to become much worse during the move."),
        H2("5.4 When no bed is free"),
        P("The «Registration In-Charge» starts the bed plan when «90 per cent» of beds are occupied, or when "
          "the last bed in a ward is given out, and informs the «Medical Superintendent» during the same "
          "shift. The staff then take these steps in order:"),
        LI("Ask the treating doctors to review which patients are ready to go home."),
        LI("Keep the waiting patient in «the observation area», where a nurse watches the patient and "
           "treatment can continue."),
        LI("If no bed will be free within «________ hours», arrange a move to «name of partner hospital» "
           "after that hospital confirms that it has a bed."),
        P("The patient and family are told what is happening, how long they may have to wait and what choices "
          "they have. Staff write down what was explained and what the family decided."),
        H2("5.5 Seeing the most urgent patients first"),
        P("Patients are not always seen in the order in which they arrive. A doctor or trained nurse decides "
          "how urgent each case is. This sorting is called «triage». " + H + " uses three groups:"),
        LI("«Emergency»: life or a limb is in danger. The patient is treated immediately.", ),
        LI("«Urgent»: the patient could become worse if made to wait. The patient is seen ahead of routine "
           "cases, within «30 minutes»."),
        LI("«Routine»: the patient is stable and is seen in turn."),
        P("A notice at «the registration counter and emergency entrance» explains to patients why some people "
          "are taken first. Front-office staff call a nurse at once if a waiting patient looks very unwell."),
        H2("5.6 Receiving patients from other hospitals and sending patients out"),
        P("When a patient comes from another hospital, the patient is assessed on arrival, registered, and "
          "given a hospital ID number. The papers and reports from the other hospital are kept in the file."),
        P("A patient is sent to another hospital when we do not have the care needed, when more advanced care "
          "is required, or when the patient or family asks to move. Before the patient leaves:"),
        LI("the doctor gives the treatment needed to stabilise the patient;"),
        LI("the receiving hospital agrees to accept the patient, and the name of the person who agreed is "
           "written down;"),
        LI("a transfer summary is prepared with the diagnosis, treatment given, reason for the move and the "
           "patient's condition when leaving;"),
        LI("suitable transport and, if needed, an accompanying nurse or doctor are arranged;"),
        LI("the reason, the risks and the choices are explained, and the patient or family gives consent."),
        P("A copy of the transfer summary stays in the patient's file."),
    ])

    replace_section(doc, "6. Stop-work authority", [
        P("«Stop-work authority» means that any staff member may pause a step that would put a patient in "
          "danger. Any staff member may stop a move to another hospital if the patient has not been "
          "stabilised, or if the receiving hospital has not agreed to accept the patient."),
        P("Pausing the move never means pausing treatment. The staff member informs the «treating doctor» or "
          "«Medical Superintendent» immediately, and care continues while the problem is solved.")])

    roles = [
        ("Medical Superintendent", "Makes sure these steps are in place, that there are enough staff and "
         "facilities to follow them, and that problems are corrected."),
        ("Registration In-Charge", "Runs registration every day, keeps the ID numbers correct, starts the bed "
         "plan and keeps the registration records."),
        ("Registration and front-office staff", "Identify and register each patient, take general consent "
         "where this is their assigned task, and call a nurse when a waiting patient looks unwell."),
        ("Treating doctors", "Decide on admission, check that we can give the care needed, decide urgency "
         "and authorise any move to another hospital."),
        ("Nurses", "Carry out triage where trained, watch waiting patients, and prepare patients for transfer."),
        ("Quality Coordinator", "Checks every three months that this policy is being followed and follows up "
         "corrections."),
    ]
    els = []
    for role, text in roles:
        els += [P("", bold_lead=role), LI(text)]
    replace_section(doc, "7. Governance and responsibility", els)

    replace_section(doc, "8. Quality monitoring", [
        P("Every three months the Quality Coordinator looks at a sample of «20» registrations and all "
          "transfers, and checks the following:"),
        LI("Each patient has one hospital ID number, and there are no duplicate numbers."),
        LI("Admissions have a doctor's advice, and general consent is on file."),
        LI("Where a patient was not admitted, the reason and the advice given are recorded."),
        LI("The bed plan was started when it should have been."),
        LI("Urgent patients were seen ahead of routine patients."),
        LI("Each transfer has the receiving hospital's agreement, a transfer summary and consent."),
        P("If the same problem happens again, the team finds out why it happens (root cause analysis) and "
          "agrees on an action to correct it and stop it from returning (corrective and preventive action, "
          "or CAPA)."),
        P("This policy is reviewed «once a year», and sooner if services, bed numbers or the law change.")])

    ps = doc.paragraphs
    t9 = next(p for p in ps if p.text.startswith("All registration, nursing and medical staff"))
    t9.runs[0].text = ("All registration, nursing and medical staff learn this policy when they join and again "
                       "«once a year». The training uses real examples from this hospital, including an "
                       "unknown patient, a full ward and a patient who must be moved.")
    for r in t9.runs[1:]:
        r.text = ""

    acr = next(t for t in doc.tables if t.rows[0].cells[0].text == "Abbreviation")
    meanings = {"PRE": ("OPD", "out-patient department"),
                "CAPA": ("CAPA", "corrective and preventive action"),
                "OE": ("OE", "objective element (one measurable requirement in a NABH standard)"),
                "SHCO": ("SHCO", "small healthcare organisation")}
    for row in acr.rows[1:]:
        k = row.cells[0].text
        if k in meanings:
            set_cell(row.cells[0], meanings[k][0])
            set_cell(row.cells[1], meanings[k][1])

    trace = next(t for t in doc.tables if t.rows[0].cells[0].text == "OE")
    req = {
        "AAC.2.a": "Patients are registered and admitted by fixed, known steps.",
        "AAC.2.b": "Each patient gets one hospital ID number when registration finishes.",
        "AAC.2.c": "We admit only those whose care we are able to provide.",
        "AAC.2.d": "Staff know what to do when every bed is taken.",
        "AAC.2.e": "The more urgent the medical need, the sooner the patient is served.",
        "AAC.2.f": "Moves into and out of the hospital, and referrals, are safe and recorded.",
    }
    where = {
        "AAC.2.a": "Section 5.1; Section 4, rules 1 and 3",
        "AAC.2.b": "Section 5.2; Section 4, rule 2",
        "AAC.2.c": "Section 5.3; Section 4, rules 1 and 4",
        "AAC.2.d": "Section 5.4",
        "AAC.2.e": "Section 5.5",
        "AAC.2.f": "Section 5.6; Section 4, rule 5; Section 6",
    }
    for row in trace.rows[1:]:
        code = row.cells[0].text
        set_cell(row.cells[2], req[code])
        set_cell(row.cells[3], where[code])

    records = {
        "AAC.2.a": ["Registration and admission log (AAC.2 Record 01).",
                    "Admission notes showing the doctor's advice and general consent.",
                    "Log of patients registered with a temporary name (AAC.2 Record 02)."],
        "AAC.2.b": ["Monthly duplicate ID number check (AAC.2 Record 03).",
                    "Case papers and reports carrying the same hospital ID number."],
        "AAC.2.c": ["Log of patients not admitted, with reason and advice (AAC.2 Record 04)."],
        "AAC.2.d": ["Bed shortage log, including what the family was told (AAC.2 Record 05)."],
        "AAC.2.e": ["Urgency log for emergency and urgent cases (AAC.2 Record 06).",
                    "The notice about the order in which patients are seen."],
        "AAC.2.f": ["Transfer and referral log (AAC.2 Record 07).",
                    "Copies of transfer summaries and consent."],
    }
    els = [P("These are the records that show the policy is working. They are listed under each NABH code.")]
    for code, items in records.items():
        els.append(H2(f"{code}: {req[code]}"))
        els += [LI(i) for i in items]
    replace_section(doc, "13. Required Records", els)

    els = [kit.make("li", t, url=u) for t, u in REFS]
    els.append(P("Internal documents of " + H + ": SOP on registration and admission (AAC/SOP/02A); bed plan; "
                 "transfer and referral procedure; triage guide."))
    els.append(P(APPLIES))
    replace_section(doc, "14. References", els)

    replace_section(doc, "Disclaimer", [
        P("This document is a template for " + H + ". Read it, change it to match how your hospital works, "
          "and get it formally approved before use. Fill every blank marked " + BLANK + " and confirm or "
          "change every suggestion shown in « »."),
        P("Most of this policy is based on NABH accreditation requirements. Where a law or court judgment is "
          "named, check how it applies in your State. This document is not legal advice."),
        P("This document is not issued or approved by NABH, the World Health Organization or any government "
          "body. Rights in the NABH standards remain with NABH.")])

    a4(doc.sections[0])
    doc.save(HERE / "SHCO AAC.2 Policy sample.docx")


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
def build_sop():
    doc, kit = shell("«AAC/SOP/02A»", "SOP: Registration and Admission")
    P = lambda t, **k: add(doc, kit.make("p", t, **k))
    H1 = lambda t: add(doc, kit.make("h1", t))
    H2 = lambda t: add(doc, kit.make("h2", t))
    LI = lambda t, **k: add(doc, kit.make("li", t, **k))

    def table(rows, widths):
        t = grid(doc, rows, widths, bold_first_row=True, fill_rows={0: "D9E2F3"})
        t.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
        for r in t.rows:
            r._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        prev = t._tbl.getprevious()
        if prev is not None and prev.tag == qn("w:p"):
            Paragraph(prev, doc._body).paragraph_format.keep_with_next = True
        for r in t.rows[:-1]:
            for c in r.cells:
                c.paragraphs[0].paragraph_format.keep_with_next = True
        add(doc, kit.make("p", ""))

    def step(title, why, who, steps, source=None, say=None):
        H2(title)
        P(" " + why, bold_lead="Why this step matters:")
        P(" " + who, bold_lead="Who does it:")
        for i, s in enumerate(steps, 1):
            P(f"{i}. {s}")
        if say:
            P(" “" + say + "”", bold_lead="What you can say:")
        if source:
            P(" " + source, bold_lead="Source:")

    add(doc, kit.make("title", "Standard Operating Procedure: Registration and Admission of Patients"))
    add(doc, kit.make("title", H))
    P("NABH SHCO codes: AAC.2.a, AAC.2.b and AAC.2.c")
    box(doc, kit, "Why this SOP exists (read this first if you are new)",
        "At night, an unconscious man is brought to the hospital with no papers. The person at the desk must "
        "not wait to learn his name before help starts. The same desk, on a busy morning, must not give a "
        "second ID number to a woman who visited last year, because her old allergy record would then be "
        "missed. These steps tell you exactly what to do in both situations and on every ordinary day.")
    grid(doc, [
        ["SOP No.", "«AAC/SOP/02A»"], ["Version", "2.0"], ["Date of implementation", BLANK],
        ["Review", "«Once a year», or sooner if the process changes"],
        ["Follows policy", "Policy on Registration, Admission and Transfer («AAC/POL/02»)"],
        ["Prepared by", "«Registration In-Charge»   Name: " + BLANK + "   Signature: " + BLANK],
        ["Reviewed by", "«Quality Coordinator»   Name: " + BLANK + "   Signature: " + BLANK],
        ["Approved by", "«Medical Superintendent»   Name: " + BLANK + "   Signature: " + BLANK],
    ], [45, 120], bold_first_col=True)

    H1("1. Purpose")
    P("To give registration staff, nurses and doctors one clear way to register a patient, give a hospital ID "
      "number and admit a patient safely. A new staff member should be able to work at the desk by following "
      "these steps, and should know when to stop and call for help.")
    H1("2. Scope")
    P("Use this SOP at the registration counter, OPD, emergency area, day care and admission desk, at every "
      "hour of the day, including nights, Sundays and holidays.")
    P("It covers new patients, returning patients, children, patients who cannot speak for themselves, "
      "patients sent by another hospital and patients brought in by police or members of the public.")

    H1("3. Words used in this SOP")
    table([
        ["Word", "What it means"],
        ["Registration", "Entering a person's details in our records."],
        ["Admission", "Taking a patient in for care in a ward or day-care bed, on a doctor's advice."],
        ["Hospital ID number", "The one number a patient keeps for every visit to this hospital."],
        ["Triage", "Sorting patients by how urgently they need care."],
        ["Stabilise", "To treat the patient so that the condition is not likely to become much worse."],
        ["General consent", "Agreement to ordinary examination, nursing care and treatment. It does not "
                            "cover operations or other procedures, which need their own consent."],
        ["Attendant", "The family member or other person who comes with the patient."],
        ["Medico-legal case", "A case that may involve the police or a court, such as a road accident, "
                              "assault, burn or suspected poisoning."],
    ], [40, 125])

    H1("4. Who does what")
    for role, text in [
        ("Registration staff", "identify the patient, register, give the ID number, explain what happens next "
                               "and fill in the log."),
        ("Nurse on duty", "looks at any patient who seems very unwell, decides how urgent the case is where "
                          "trained to do so, and calls the doctor."),
        ("Doctor on duty", "starts emergency treatment, decides on admission and checks that we can give the "
                           "care needed."),
        ("Registration In-Charge", "checks the log every day, solves problems at the desk and looks for "
                                   "duplicate ID numbers every month."),
        ("Quality Coordinator", "checks every three months that the steps are being followed."),
    ]:
        LI(" " + text, bold_lead=role + ":")

    H1("5. Keep ready at the start of every shift")
    P("The person taking over the desk checks the items below before the first patient. Anything missing is "
      "reported to the «Registration In-Charge» during the same shift.")
    for t in [
        "Computer or software working, with your own login. Never use another person's login.",
        "Printer, ID cards or slips, and blank case papers.",
        "General consent forms in «Gujarati, Hindi and English».",
        "Registration and admission log (AAC.2 Record 01) and temporary name log (AAC.2 Record 02).",
        "Manual register and the block of spare numbers, for use if the software stops working.",
        "Current list of services of " + H + " and the list of doctors on duty.",
        "Phone numbers of the emergency area, doctor on duty, wards, «ambulance» and «police station».",
        "Number of free beds in each ward, taken from «the nurse in charge or the bed board».",
        "Wheelchair and stretcher at the entrance.",
        "Handover from the last shift: patients still waiting, patients with temporary names and any "
        "registration not yet completed.",
    ]:
        LI(t)

    H1("6. Procedure")
    P("Follow the steps in this order. Step 6.1 comes first for every person, even when there is a queue.")

    step("6.1 First, look for an emergency",
         "A few minutes spent on a form can cost a life.",
         "Whoever sees the patient first, including registration and security staff.",
         ["Look at every person as soon as they arrive. Is the person unconscious or very drowsy, struggling "
          "to breathe, bleeding heavily, having chest pain, having a fit, badly burnt, badly injured or "
          "suddenly unable to move one side of the body?",
          "Also act at once for a pregnant woman with pain or bleeding, and for a baby or child who is limp, "
          "not responding or breathing with difficulty.",
          "If the answer is yes, or if you are not sure, call the nurse and doctor immediately and help take "
          "the patient to the emergency area on a stretcher or wheelchair. Do not ask for papers or payment "
          "first. Do not send the patient to stand in a queue.",
          "Register the patient while treatment is going on, or after the patient is stable. Take the details "
          "from the attendant or the person who brought the patient.",
          "If it may be a medico-legal case, tell the doctor and follow the «medico-legal case procedure». "
          "Informing the police never delays treatment."],
         "Clinical Establishments Act, 2010, § 12(2); Parmanand Katara v. Union of India (1989).",
         "Please come this way. The doctor will see you now. We will take your details afterwards.")

    step("6.2 Greet the patient and find out why they have come",
         "Knowing the reason early sends the patient to the right place and avoids paying for the wrong visit.",
         "Registration staff.",
         ["Greet the person and speak in a language they understand. If nobody on duty speaks it, ask the "
          "attendant or a staff member who does.",
          "Ask what the problem is, whether they have visited before, and whether another hospital or doctor "
          "has sent them. Keep any referral letter and reports with the case paper.",
          "Offer a seat or priority service to «senior citizens, pregnant women, persons with disability and "
          "parents with small babies».",
          "Tell the patient the charges for registration and consultation before collecting any money.",
          "Do not ask about the illness loudly where other people can hear."],
         None,
         "Good morning. Have you been to our hospital before? What problem have you come with today?")

    step("6.3 Identify the patient",
         "If the patient is identified wrongly, the wrong medicine or test result can reach the patient.",
         "Registration staff.",
         ["Ask the patient to say their full name and date of birth. Ask them to say it; do not read it out "
          "for them to agree.",
          "Where there is no date of birth, use the full name with the mobile number or a photo identity "
          "document. Never use the bed or room number.",
          "Do not refuse care only because the patient has no identity document.",
          "For a child, record the child's name and date of birth and the name, relationship and mobile "
          "number of the parent or guardian.",
          "For a newborn not yet named, use «Baby of» followed by the mother's name, with the date and time "
          "of birth. For twins, add «Twin 1» and «Twin 2».",
          "If two patients have the same or very similar names, mark both files with a «name alert» and "
          "check a third detail every time."],
         "World Health Organization Collaborating Centre for Patient Safety Solutions (2007).",
         "Please tell me your full name and your date of birth.")

    step("6.4 When the patient cannot be identified",
         "Treatment cannot wait for a name, but the patient must still be traceable.",
         "Registration staff, with the nurse on duty.",
         ["Register the patient as «Unknown Male 1» or «Unknown Female 1» with the date. Use the next number "
          "for the next unknown patient.",
          "Give a hospital ID number and put the temporary name and number on the patient's wrist band, case "
          "paper and sample labels.",
          "Write down who brought the patient, with name and phone number, the time and the place where the "
          "patient was found, if known.",
          "Ask the nurse to list the belongings in front of a witness and keep them under the «patient "
          "belongings procedure».",
          "Enter the case in the temporary name log (AAC.2 Record 02) and inform the «police» where the "
          "medico-legal case procedure requires it.",
          "When the real identity is known, correct the name in all places, keep the same ID number and tell "
          "the ward, laboratory and pharmacy about the change."])

    step("6.5 Search first, then give one hospital ID number",
         "One person with two numbers has a history split into two files, so an allergy can be missed.",
         "Registration staff.",
         ["Search the software or index register by mobile number, then by name and date of birth. Try other "
          "spellings of the name, and the name before marriage if the patient says it has changed.",
          "If the patient already has a number, use it again. Update the address and phone number if they "
          "have changed.",
          "If there is no earlier number, enter the «name, age or date of birth, sex, address, mobile number "
          "and family contact person» and create one new number.",
          "Collect only the details needed for care, billing and legal duties.",
          "Read the main details back to the patient so that spelling mistakes are caught at once.",
          "Write or print the number on the case paper and give the patient a card or slip with it.",
          "If you find that one person already has two numbers, do not delete either one yourself. Tell the "
          "«Registration In-Charge», who joins the records and notes it in the duplicate number check "
          "(AAC.2 Record 03)."],
         "The Digital Personal Data Protection Act, 2023.",
         "This is your hospital number. Please bring it every time you come.")

    step("6.6 Send the patient to the right place",
         "A registered patient who does not know where to go can sit unnoticed while becoming worse.",
         "Registration staff.",
         ["Tell the patient which doctor or department they will see, where it is, their turn number and the "
          "expected waiting time.",
          "Send the case paper to the OPD nurse within «5 minutes».",
          "Explain that urgent patients are taken first, so the order can change.",
          "Keep watching the waiting area. If a patient looks worse, sweats, faints, vomits repeatedly or "
          "complains of chest pain or breathing difficulty, call the nurse at once.",
          "If the wait becomes much longer than you said, tell the patients and give the new time."],
         None,
         "Please sit near room number two. It may take about twenty minutes. If you feel worse, tell me "
         "immediately.")

    step("6.7 Check that we can give the care needed",
         "Admitting a patient we cannot treat wastes time that the patient may not have.",
         "Doctor on duty. Registration staff help with the information.",
         ["Look at the current list of services of " + H + " (AAC.1).",
          "The doctor checks that a suitable doctor, the needed tests, equipment, medicines and a suitable "
          "bed are available now, not only on the printed list.",
          "If we cannot give the care, the doctor explains this to the patient and family and tells them "
          "which hospital can. Offer help to contact that hospital and to arrange transport.",
          "In an emergency, first stabilise the patient and then follow the transfer procedure.",
          "Enter the reason and the advice in the log of patients not admitted (AAC.2 Record 04). Do this "
          "even when the family leaves quickly."],
         None,
         "We do not have the treatment you need here. The doctor will explain, and we will help you reach "
         "the right hospital.")

    step("6.8 Admit the patient",
         "A clear admission record tells every later staff member who is responsible and where the patient is.",
         "Doctor on duty advises. Registration staff and nurse complete the admission.",
         ["Admit only on the doctor's written advice, which shows the date, time, reason and ward needed.",
          "Check the bed board. If no bed is free, inform the «Registration In-Charge», keep the patient "
          "where a nurse can watch them, and follow section 5.4 of the policy. Enter it in the bed shortage "
          "log (AAC.2 Record 05).",
          "Record the admitting doctor, date, time, ward, bed and first (provisional) diagnosis.",
          "Explain the expected charges, the deposit if any, the visiting rules and any insurance or scheme "
          "papers needed. For cashless cases, start the «insurance approval» without holding back urgent "
          "treatment.",
          "Ask about allergies and current medicines, and tell the ward nurse. The nurse and doctor confirm "
          "them during assessment.",
          "Put an identification band on the patient with «the full name and hospital ID number»."])

    step("6.9 Take general consent",
         "The patient has a right to know what they are agreeing to before they sign.",
         "«Registration staff or nurse trained for this task».",
         ["Explain the form in simple words, in the patient's language: what care it covers, that "
          "information is kept private, and that operations and procedures need separate consent.",
          "Ask if there are questions. Call the doctor for any question about the illness or treatment.",
          "Take the signature or thumb impression of the patient if the patient is an adult who can "
          "understand and decide.",
          "For a child, or a patient who cannot decide, take it from the parent, guardian or family member, "
          "and write the relationship and the reason.",
          "Record the date, time and the name of the staff member who explained. «A thumb impression also "
          "needs a witness.»",
          "In an emergency where no one can consent, do not delay life-saving treatment. The doctor records "
          "the reason in the case paper."],
         None,
         "This form says you agree to examination and routine treatment. For any operation we will explain "
         "again and ask you separately. Do you have any question?")

    step("6.10 Take the patient to the ward and hand over",
         "Patients are most easily forgotten while they are moving from one place to another.",
         "«Ward attendant or nurse».",
         ["Call the ward before moving the patient and make sure the bed is ready.",
          "Take the patient by wheelchair or stretcher if the patient is weak, giddy or in pain. A very ill "
          "patient goes with a nurse.",
          "Hand over the case paper, reports and belongings list to the ward nurse. The nurse checks the "
          "identification band and notes the time of arrival.",
          "Enter the registration and admission in the log (AAC.2 Record 01)."])

    H1("7. Difficult situations")
    table([
        ["If this happens", "Do this"],
        ["The family cannot pay at once.",
         "Do not delay emergency treatment. Inform the «Medical Superintendent» or duty manager about "
         "payment and any government scheme."],
        ["The patient refuses admission although the doctor advises it.",
         "The doctor explains the risks. Record the refusal with signature and time, and tell the patient "
         "when to come back."],
        ["The patient refuses to sign general consent.",
         "Do not force or sign for them. Call the doctor. Emergency life-saving care continues."],
        ["The patient does not want to give a mobile number or identity document.",
         "Explain why it is asked. Register with the details available and note what is missing."],
        ["Many injured people arrive together.",
         "Call the doctor and «Medical Superintendent», use temporary numbers and follow the «disaster "
         "plan»."],
        ["A relative or visitor asks about a patient.",
         "Do not give medical information at the desk. Follow the patient's wishes and refer them to the "
         "treating doctor."],
        ["Someone is angry about the waiting time.",
         "Stay calm, explain the order of urgency and give a new time. Call the «Registration In-Charge» if "
         "needed."],
        ["The patient is dead on arrival.",
         "Call the doctor, who examines and records. Follow the «medico-legal case procedure». Treat the "
         "family with privacy and respect."],
    ], [60, 105])

    H1("8. If the computer or software is not working")
    for i, s in enumerate([
        "Tell the «Registration In-Charge» and «IT support» at once, and note the time it stopped.",
        "Use the manual register and take numbers only from the spare block kept for this purpose.",
        "Ask every patient for the old hospital card. If they have one, write the old number.",
        "When the software works again, enter all manual entries the same day, search for earlier numbers "
        "and join any duplicates.",
        "Note the start and end time of the breakdown in the manual register and sign it.",
    ], 1):
        P(f"{i}. {s}")

    H1("9. Time targets")
    P("These are suggested targets for " + H + " to confirm or change. They are not figures set by NABH.")
    table([
        ["Activity", "Target"],
        ["A patient with signs of an emergency is taken to a nurse or doctor", "Immediately"],
        ["Registration of a returning patient", "Within «3 minutes»"],
        ["Registration of a new patient", "Within «7 minutes»"],
        ["Case paper reaches the OPD nurse", "Within «5 minutes» of registration"],
        ["Admission formalities after the doctor's advice, when a bed is free", "Within «30 minutes»"],
        ["Manual entries typed into the software after a breakdown", "Same day"],
    ], [120, 45])

    H1("10. Checking the work")
    P("At the end of each day, the «Registration In-Charge» checks that every row of the log is complete, that "
      "admitted patients have consent on file and that temporary names are being followed up.")
    P("Every three months, the Quality Coordinator checks a sample of «20» registrations. For each repeated "
      "problem, the team finds the cause, agrees on one action, names the person responsible and sets a date.")
    P("A wrong identification, or a delay that may have harmed a patient, is reported the same day through the "
      "«incident reporting form». Honest reporting is not punished.")

    H1("11. Training")
    P("Every new registration staff member learns this SOP before working alone, and again «once a year». The "
      "trainer asks the person to show these five tasks: act on an emergency, identify a patient, find an old "
      "ID number, register an unknown patient and explain general consent.")

    H1("12. Records")
    for t in ["AAC.2 Record 01: Registration and admission log.",
              "AAC.2 Record 02: Patients registered with a temporary name.",
              "AAC.2 Record 03: Duplicate ID number check.",
              "AAC.2 Record 04: Patients not admitted.",
              "AAC.2 Record 05: Bed shortage log."]:
        LI(t)
    H1("13. Related documents")
    for t in ["Policy on Registration, Admission and Transfer («AAC/POL/02»).",
              "Policy on Defined Healthcare Services («AAC/POL/01»).",
              "SOP on bed shortage and urgency (AAC.2.d and AAC.2.e).",
              "SOP on transfer and referral (AAC.2.f).",
              "«Medico-legal case procedure, patient belongings procedure, disaster plan and incident "
              "reporting form»."]:
        LI(t)
    H1("14. References")
    for t, u in REFS:
        LI(t, url=u)
    P(APPLIES)
    H1("15. Review")
    P("The Registration In-Charge and Quality Coordinator review this SOP «once a year», and sooner after a "
      "wrong identification, a duplicate number or a complaint about delay at registration.")

    head = add(doc, kit.make("h1", "Desk checklist (print this page and keep it at the counter)"))
    Paragraph(head, doc._body).paragraph_format.page_break_before = True
    table([
        ["No.", "Ask yourself"],
        ["1", "Is this an emergency? If yes or not sure, call the nurse and doctor now."],
        ["2", "Have I spoken in a language the patient understands?"],
        ["3", "Have I checked two details to identify the patient?"],
        ["4", "Have I searched for an old hospital ID number?"],
        ["5", "Have I read the main details back to the patient?"],
        ["6", "Does the patient know where to go and how long to wait?"],
        ["7", "For admission: is there a doctor's written advice?"],
        ["8", "For admission: is general consent explained, signed, dated and timed?"],
        ["9", "For admission: is the identification band on, and has the ward been called?"],
        ["10", "Have I filled in the log now, not later?"],
    ], [15, 150])
    doc.save(HERE / "SHCO AAC.2 SOP sample.docx")


# ================================================================= RECORD ===
def build_record():
    doc, kit = shell("«AAC/REC/02-01»", "Registration and Admission Log", landscape=True)
    P = lambda t, **k: add(doc, kit.make("p", t, **k))
    LI = lambda t, **k: add(doc, kit.make("li", t, **k))
    H1 = lambda t: add(doc, kit.make("h1", t))

    add(doc, kit.make("title", "AAC.2 Record 01: Registration and Admission Log"))
    add(doc, kit.make("title", H))
    P("NABH SHCO codes: AAC.2.a and AAC.2.b")
    box(doc, kit, "What is this record?",
        "A daily list of the patients registered or admitted. It shows that each patient was identified, "
        "received one hospital ID number and, if admitted, had a doctor's advice and consent.", 250)

    H1("How to fill this in")
    cols = [
        ("Date and time", "when the registration was done."),
        ("Hospital ID No.", "the patient's one permanent number."),
        ("Patient name", "full name, or the temporary name for an unknown patient."),
        ("Age / Sex", "age in years (months for babies) and sex."),
        ("Identity checked by", "the two details used, for example name and date of birth."),
        ("Visit type", "OPD, day care, in-patient or emergency."),
        ("General consent", "Yes or No for admitted patients. Write NA for OPD if your hospital does not "
                            "take it there."),
        ("Admitting doctor, ward / bed", "only for admitted and day-care patients. Otherwise write NA."),
        ("Staff initials", "the person who made the entry."),
    ]
    for c, how in cols:
        LI(" " + how, bold_lead=c + ":")
    P("Fill the row at the time of registration, not at the end of the day. Do not leave a box empty; write NA "
      "if it does not apply. To correct a mistake, draw one line through it, write the correct entry and put "
      "your initials. Never use whitener. Keep this log where only authorised staff can see it, because it "
      "holds personal details.")

    br = add(doc, kit.make("h1", "Log sheet"))
    Paragraph(br, doc._body).paragraph_format.page_break_before = True
    P("Month and year: " + BLANK + "      Sheet No.: " + BLANK)
    head = [c for c, _ in cols]
    note = ["WORKED EXAMPLE, FOR TRAINING ONLY. This is not a real patient."] + [""] * 8
    example = ["14-02-2026, 10:05", "SH-000142", "Example Patient A", "52 y / F", "Name and date of birth",
               "In-patient", "Yes", "Dr. Example, General ward / Bed 4", "XY"]
    rows = [head, note, example] + [[""] * 9 for _ in range(12)]
    t = grid(doc, rows, [26, 24, 38, 16, 32, 24, 22, 46, 22], bold_first_row=True,
             fill_rows={0: "D9E2F3", 1: "FFF2CC", 2: "FFF2CC"})
    m = t.rows[1].cells[0].merge(t.rows[1].cells[8])
    for extra in m.paragraphs[1:]:
        if not extra.text:
            extra._p.getparent().remove(extra._p)
    trh = OxmlElement("w:tblHeader")
    t.rows[0]._tr.get_or_add_trPr().append(trh)
    P("Checked by Registration In-Charge: " + BLANK + "   Date: " + BLANK)

    H1("References")
    for t_, u in [REF_NABH, REF_WHO]:
        LI(t_, url=u)
    doc.save(HERE / "SHCO AAC.2 Record sample.docx")


if __name__ == "__main__":
    build_policy()
    build_sop()
    build_record()
    print("built")
