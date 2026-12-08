# -*- coding: utf-8 -*-
"""Build the whole SHCO AAC set into ./out. Run: python3 build_aac.py"""
import shutil

import engine as E
from engine import B, OUT
from c13 import P1, S1, P3, S3
from c456 import P4, S4A, S4B, P5, S5, P6, S6
from c78 import P7, S7, P8, S8
from records import R
import aac2
import permission

for sub in ("policies", "sops", "records"):
    shutil.rmtree(OUT / sub, ignore_errors=True)
    (OUT / sub).mkdir(parents=True)

for p in (P1, P3, P4, P5, P6, P7, P8):
    E.policy(p)
for s in (S1, S3, S4A, S4B, S5, S6, S7, S8):
    E.sop(s)
aac2.build()
for r in R:
    E.record(r)
permission.add(OUT)
print({sub: len(list((OUT / sub).glob("*.docx"))) for sub in ("policies", "sops", "records")})
