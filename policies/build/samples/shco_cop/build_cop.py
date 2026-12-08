# -*- coding: utf-8 -*-
"""Build the SHCO COP set (COP.1 to COP.13) into ./out. Run: python3 build_cop.py"""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "shco_aac"))
import engine as E  # noqa: E402
import refs_cop  # noqa: E402,F401
from c1_4 import P1, S1, P2, S2, P3, S3, P4, S4  # noqa: E402
from c5_9 import P5, S5, P6, S6, P7, S7, P8, S8, P9, S9  # noqa: E402
from c10_13 import P10, S10, P11, S11, P12, S12, P13, S13  # noqa: E402
import importlib.util  # noqa: E402

spec = importlib.util.spec_from_file_location("cop_records", HERE / "records.py")
records = importlib.util.module_from_spec(spec)
spec.loader.exec_module(records)

E.CH, E.OUT = "COP", HERE / "out"
for sub in ("policies", "sops", "records"):
    shutil.rmtree(E.OUT / sub, ignore_errors=True)
    (E.OUT / sub).mkdir(parents=True)
for p in (P1, P2, P3, P4, P5, P6, P7, P8, P9, P10, P11, P12, P13):
    E.policy(p)
for s in (S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13):
    E.sop(s)
for r in records.R:
    E.record(r)
import permission
permission.add(E.OUT)
print({sub: len(list((E.OUT / sub).glob("*.docx"))) for sub in ("policies", "sops", "records")})
