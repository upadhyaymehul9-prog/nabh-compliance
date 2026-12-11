# -*- coding: utf-8 -*-
"""Collect the NABH level (CORE / Commitment / Achievement / Excellence, with or without asterisk) for each code,
from the policy req tables already in the AAC and COP builds."""
import importlib
import importlib.util
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SAMPLES = HERE.parent
sys.path.insert(0, str(SAMPLES / "shco_aac"))
sys.path.insert(0, str(SAMPLES / "shco_cop"))


def _scan(mod, out):
    for v in vars(mod).values():
        if isinstance(v, dict) and "req" in v:
            for row in v["req"]:
                out[row[0]] = row[1]


def aac():
    out = {}
    for m in ("c13", "c456", "c78"):
        _scan(importlib.import_module(m), out)
    # AAC.2: policy comes from the approved sample document; read its requirement table
    from docx import Document
    doc = Document(SAMPLES / "shco_aac2" / "SHCO AAC.2 Policy sample.docx")
    for t in doc.tables:
        for row in t.rows:
            cells = [c.text.strip() for c in row.cells]
            if cells and re.fullmatch(r"AAC\.2\.[a-z]", cells[0]):
                out[cells[0]] = cells[1]
    return out


def cop():
    out = {}
    for m in ("c1_4", "c5_9", "c10_13"):
        _scan(importlib.import_module(m), out)
    return out


if __name__ == "__main__":
    a, c = aac(), cop()
    print(len(a), len(c))
    print({k: v for k, v in sorted(a.items()) if k.startswith("AAC.2")})
