# -*- coding: utf-8 -*-
"""Layout engine for the SHCO AAC set. Same look as the approved AAC.2 sample.

Writes only under ./out, never into policies/build/masters or
sop_record_masters, so no bulk upload can pick these files up before Mk says yes.
"""
import sys
from pathlib import Path

from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "shco_aac2"))
import build_sample as B  # noqa: E402
from refs import REF, CEA_KEYS  # noqa: E402

H = B.H
BLANK = B.BLANK
OUT = HERE / "out"
PURPOSE = None  # optional hook: callable(record tuple) -> [lines] (purpose section after the disclaimer)
DEFS = None  # optional hook: callable(policy or SOP dict) -> [(word, meaning)] (a "Words used" section)
BOXES = None  # optional hook: callable(record tuple) -> [(title, text)] x3 (green boxes)
CH = "AAC"  # chapter code; another chapter sets E.CH and E.OUT before building

DISCLAIMER = [
    "This is a template for " + H + ". Fill every blank and get it approved before use.",
    "It is not legal advice. Ask a lawyer how each law applies in your State.",
    "It is not issued or approved by NABH or any government body. Rights in the NABH standards remain "
    "with NABH.",
]


def sort_key(k):
    t = REF[k][0]
    return (t[4:] if t.startswith("The ") else t).lower()


def writer(doc, kit):
    def A(kind, t="", **k):
        return B.add(doc, kit.make(kind, t, **k))

    def table(rows, widths, keep=True):
        t = B.grid(doc, rows, widths, bold_first_row=True, fill_rows={0: "D9E2F3"})
        prev = t._tbl.getprevious()
        if prev is not None and prev.tag == qn("w:p"):
            Paragraph(prev, doc._body).paragraph_format.keep_with_next = True
        for r in t.rows:
            r._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        for r in (t.rows[:-1] if keep else t.rows[:1]):
            for c in r.cells:
                c.paragraphs[0].paragraph_format.keep_with_next = True
        A("p", "")
        return t

    def references(keys, heading):
        A("h1", heading)
        for k in sorted(set(keys), key=sort_key):
            A("li", REF[k][0], url=REF[k][1])
        if CEA_KEYS & set(keys):
            A("p", B.APPLIES)

    return A, table, references


def disclaimer(A):
    A("h1", "Disclaimer")
    for d in DISCLAIMER:
        A("p", d)


def policy(d):
    n = d["n"]
    no = f"«{CH}/POL/{n:02d}»"
    doc, kit = B.shell(no, d["title"])
    A, table, references = writer(doc, kit)
    A("title", d["title"])
    A("title", H)
    A("p", f"NABH SHCO standard {CH}.{n}")
    B.grid(doc, B.control_rows(no), [45, 120], bold_first_col=True)
    A("p", B.NOTE)
    A("h1", "1. Purpose and scope")
    for line in d["purpose"]:
        A("li", line)
    if DEFS:
        items = DEFS(d)
        if items:
            A("h1", "Words used in this policy")
            A("p", "Our own plain-language meanings (good practice, not NABH text).")
            table([["Word", "What it means"]] + [list(x) for x in items], [55, 110], keep=False)
    A("h1", "2. Policy")
    for i, (head, lines) in enumerate(d["topics"], 1):
        A("h2", f"2.{i} {head}")
        for line in lines:
            A("li", line)
    A("h1", "3. NABH requirements covered")
    table([["Code", "Level", "What it asks (in our words)", "Section"]] + [list(r) for r in d["req"]],
          [20, 28, 94, 23])
    if any(r[1].endswith("*") for r in d["req"]):
        A("p", "* The standard asks for written guidance.")
    references(d["refs"], "4. References")
    disclaimer(A)
    doc.save(OUT / "policies" / f"{CH}.{n}_v2_master.docx")


def sop(d):
    no = d["no"]
    doc, kit = B.shell(no, d["short"])
    A, table, references = writer(doc, kit)
    A("title", "Standard Operating Procedure: " + d["title"])
    A("title", H)
    A("p", "NABH SHCO codes: " + d["codes"])
    B.grid(doc, B.control_rows(no), [45, 120], bold_first_col=True)
    A("p", "The references for this document are listed at the end. Fill the page \"Fill once before use\", "
           "at the end, before approval.")
    A("h1", "1. Purpose")
    A("p", d["purpose"])
    if DEFS:
        items = DEFS(d)
        if items:
            A("h2", "Words used in this procedure")
            A("p", "Our own plain-language meanings (good practice, not NABH text).")
            table([["Word", "What it means"]] + [list(x) for x in items], [55, 110], keep=False)
    num = 1
    for head, blocks in d["sections"]:
        num += 1
        A("h1", f"{num}. {head}")
        sub = 0
        for b in blocks:
            if isinstance(b, str):
                A("p", b)
            elif b[0] == "h2":
                sub += 1
                A("h2", f"{num}.{sub} {b[1]}")
            elif b[0] == "steps":
                for i, s in enumerate(b[1], 1):
                    A("p", f"{i}. {s}")
            elif b[0] == "bul":
                for s in b[1]:
                    A("li", s)
            elif b[0] == "table":
                table(b[1], b[2])
    A("h1", f"{num + 1}. Training and incidents")
    A("li", "New staff are trained in this procedure when they join, and staff are trained again as part of "
            "continuing training.")
    A("li", "A mistake, harm or near miss linked to this procedure is reported through the hospital's incident "
            "system. The system does not punish the person who reports, keeps the report confidential, and is "
            "used to learn and to improve.")
    keys = list(d["refs"]) + ["NABH", "INC"]
    references(keys, f"{num + 2}. References")
    A("h2", "Which reference supports which section")
    table([["Section", "Reference"]] + [list(r) for r in d["map"]] + [["Training and incidents",
          "NABH (2022); WHO (2020)"]], [60, 105])
    disclaimer(A)
    A("h1", "Fill once before use")
    table([["Item", "Our hospital's details"]] + [[x, ""] for x in d["fill"]], [90, 75])
    doc.save(OUT / "sops" / d["file"])


def record(r):
    name, code, num, title, codes, shows, cols, example, refs = r
    no = f"«{CH}/REC/{code:02d}-{num:02d}»"
    doc, kit = B.shell(no, title, landscape=True)
    A, table, references = writer(doc, kit)
    A("title", f"{CH}.{code} Record {num:02d}: {title}")
    A("title", H)
    A("p", "NABH SHCO codes: " + codes)
    if BOXES:
        for box_title, box_text in BOXES(r):
            bt = B.grid(doc, [[box_title], [box_text]], [250], bold_first_row=True,
                        fill_rows={0: "E2F0D9", 1: "E2F0D9"})
            for row in bt.rows:
                row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
            for row in bt.rows[:-1]:
                for c in row.cells:
                    c.paragraphs[0].paragraph_format.keep_with_next = True
            sp = OxmlElement("w:p")
            sp_ppr = OxmlElement("w:pPr")
            sp_sp = OxmlElement("w:spacing")
            sp_sp.set(qn("w:before"), "0")
            sp_sp.set(qn("w:after"), "0")
            sp_sp.set(qn("w:line"), "120")
            sp_sp.set(qn("w:lineRule"), "exact")
            sp_ppr.append(sp_sp)
            sp.append(sp_ppr)
            B.add(doc, sp)
    else:
        A("h1", "What this record shows")
        for s in shows:
            A("li", s)
    A("h1", "Log sheet")
    A("p", "Month and year: " + BLANK + "      Sheet No.: " + BLANK)
    k = len(cols)
    assert len(example) == k, name
    weight = [max(len(c), len(e), 10) ** 0.6 for c, e in zip(cols, example)]
    widths = [round(250 * w / sum(weight)) for w in weight]
    if BOXES:  # keep every word whole: give each column room for its longest word, share the rest by weight
        def _longest(*texts):
            return max((len(x) for t in texts for x in str(t).split()), default=4)
        mins = [_longest(c, e) * 1.9 + 4.5 for c, e in zip(cols, example)]
        if sum(mins) > 235:
            mins = [m * 235 / sum(mins) for m in mins]
        slack = 250 - sum(mins)
        widths = [round(m + slack * w / sum(weight)) for m, w in zip(mins, weight)]
    note = ["WORKED EXAMPLE, FOR TRAINING ONLY. This is not real data."] + [""] * (k - 1)
    rows = [cols, note, example] + [[""] * k for _ in range(10)]
    t = B.grid(doc, rows, widths, bold_first_row=True, fill_rows={0: "D9E2F3", 1: "FFF2CC", 2: "FFF2CC"})
    m = t.rows[1].cells[0].merge(t.rows[1].cells[k - 1])
    for extra in m.paragraphs[1:]:
        if not extra.text:
            extra._p.getparent().remove(extra._p)
    t.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
    for row in t.rows:
        row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    if BOXES:  # never leave the header or the "worked example" bar alone at the foot of a page
        for row in t.rows[:3]:
            for c in row.cells:
                for para in c.paragraphs:
                    para.paragraph_format.keep_with_next = True
    A("p", "Checked by: " + BLANK + "   Date: " + BLANK)
    references(list(refs) + ["NABH"], "References")
    disclaimer(A)
    if PURPOSE:
        A("h1", "What purpose does this record serve?")
        for line in PURPOSE(r):
            A("li", line)
    doc.save(OUT / "records" / f"{name}.docx")
