# -*- coding: utf-8 -*-
"""Adds one permission line, before the references, to every document that names another owner's tool.
Rule: SHCO_WRITING_RULES.md section 4, item 8."""
import re

from docx import Document

# (pattern found in a document, name to print, whom to ask)
TOOLS = [
    (r"Morse", "Morse Fall Scale", "Dr Janice M. Morse or the publisher"),
    (r"Braden", "Braden Scale", "bradenscale.com"),
    (r"Caprini", "Caprini score", "Dr J. A. Caprini or the publisher"),
    (r"Padua", "Padua score", "the authors or the publisher"),
    (r"FLACC", "FLACC pain scale", "University of Michigan"),
    (r"Aldrete", "modified Aldrete score", "Dr J. A. Aldrete or the publisher"),
    (r"NRS-2002", "NRS-2002 nutrition screen", "the authors or the publisher"),
    (r"[Pp]a?ediatric [Ee]arly [Ww]arning|Brighton", "children's early warning score", "Alan Monaghan or the publisher"),
    (r"[Oo]bstetric [Ee]arly [Ww]arning|obstetric warning|[Ee]arly [Ww]arning (chart for mothers|Record: Mother)",
     "mothers' early warning chart", "the owner of the chart you choose"),
    (r"[Pp]artograph", "partograph", "Ministry of Health and Family Welfare, or the owner of the chart you use"),
    (r"\bISMP\b|Institute for Safe Medication Practices", "ISMP lists of high-alert and confused medicines",
     "the Institute for Safe Medication Practices, ismp.org"),
    (r"Glasgow Coma Scale", "Glasgow Coma Scale", "glasgowcomascale.org"),
    (r"Triage Tool|triage tool", "WHO Interagency Integrated Triage Tool", "WHO, who.int/copyright"),
    (r"[Ss]urgical [Ss]afety [Cc]hecklist", "WHO Surgical Safety Checklist", "WHO, who.int/copyright"),
    (r"Continuum of Depth of Sedation|[Dd]epth of [Ss]edation|[Ss]edation depth",
     "sedation depth levels of the American Society of Anesthesiologists", "American Society of Anesthesiologists, asahq.org"),
]
HEAD = re.compile(r"^(\d+\. )?References$")


def text_of(doc):
    """Body text only: a tool named just inside a reference title does not need the line."""
    body = []
    for p in doc.paragraphs:
        if HEAD.match(p.text.strip()):
            break
        body.append(p.text)
    return "\n".join(body +
                     [c.text for t in doc.tables for r in t.rows for c in r.cells])


def named(doc):
    t = text_of(doc)
    return [(name, ask) for pat, name, ask in TOOLS if re.search(pat, t)]


def add(out_dir):
    count = 0
    for f in sorted(out_dir.glob("*/*.docx")):
        doc = Document(f)
        found = named(doc)
        if not found:
            continue
        head = [p for p in doc.paragraphs if HEAD.match(p.text.strip())]
        assert len(head) == 1, (f.name, len(head))
        p = head[0].insert_paragraph_before("")
        p.add_run("Permission: ").bold = True
        p.add_run("this document names " + "; ".join(f"{n} (ask {a})" for n, a in found) +
                  ". Before using any of these, read the owner's terms and take permission wherever required.")
        doc.save(f)
        count += 1
    return count
