# -*- coding: utf-8 -*-
"""Build the SHCO MOM set into ./out (test only). Run: python3 build_mom.py"""
import importlib
import importlib.util
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "shco_aac"))
sys.path.insert(0, str(HERE))
import engine as E  # noqa: E402
import refs_mom  # noqa: E402,F401

POL, SOP = [], []
for n in range(1, 10):
    m = importlib.import_module(f"m{n}")
    POL.append(getattr(m, f"P{n}"))
    SOP.append(getattr(m, f"S{n}"))

REC = []
for fn in ["records_mom"] + [f"records_mom{n}" for n in range(2, 10)]:
    spec = importlib.util.spec_from_file_location(fn, HERE / f"{fn}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    REC += mod.R

import place_columns  # noqa: E402
REC = place_columns.apply(REC)

E.CH, E.OUT = "MOM", HERE / "out"
import boxes  # noqa: E402
import purposes  # noqa: E402
sys.path.insert(0, str(HERE.parent / "shco_boxes"))
import all_boxes  # noqa: E402
E.BOXES = all_boxes.wrap(boxes.make, purposes.make)
E.PURPOSE = purposes.make
import json as _json  # noqa: E402
import words  # noqa: E402


def _defs(d):
    import re as _re
    n = d.get("n") or _re.search(r"/(\d+)", d["no"]).group(1)
    txt = _json.dumps({k: v for k, v in d.items() if k not in ("refs", "map", "req")}, ensure_ascii=False)
    return words.doc_items("MOM.%s_DOC" % n, txt)


E.DEFS = _defs
for sub in ("policies", "sops", "records"):
    shutil.rmtree(E.OUT / sub, ignore_errors=True)
    (E.OUT / sub).mkdir(parents=True)
for p in POL:
    E.policy(p)
for s in SOP:
    E.sop(s)
for r in REC:
    E.record(r)
import permission  # noqa: E402
permission.add(E.OUT)
print({sub: len(list((E.OUT / sub).glob("*.docx"))) for sub in ("policies", "sops", "records")})
import postclean  # noqa: E402
print('unused links removed:', postclean.clean_all(E.OUT))
