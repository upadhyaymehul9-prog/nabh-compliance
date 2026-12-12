# -*- coding: utf-8 -*-
"""Test build: AAC and COP records with the green boxes and the purpose section (Mk, 11 Dec 2026).
Writes only to ./out_aac/records and ./out_cop/records. Run: python3 build_aac_cop_records.py"""
import importlib.util
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SAMPLES = HERE.parent
for p in (SAMPLES / "shco_aac", SAMPLES / "shco_cop", SAMPLES / "shco_mom", HERE):
    sys.path.insert(0, str(p))
import engine as E  # noqa: E402
import refs_cop  # noqa: E402,F401
import levels  # noqa: E402
import boxes_gen  # noqa: E402
import purposes_aac  # noqa: E402
import purposes_cop  # noqa: E402
import all_boxes  # noqa: E402
import box1_texts  # noqa: E402
import permission  # noqa: E402
import postclean  # noqa: E402


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


JOBS = [("AAC", SAMPLES / "shco_aac" / "records.py", levels.aac(), purposes_aac.make, HERE / "out_aac"),
        ("COP", SAMPLES / "shco_cop" / "records.py", levels.cop(), purposes_cop.make, HERE / "out_cop")]
for ch, rec_path, lv, purpose, out in JOBS:
    recs = load(rec_path, ch.lower() + "_records").R
    E.CH, E.OUT = ch, out
    E.BOXES = all_boxes.wrap(boxes_gen.factory(lv, box1_texts.T), purpose)
    E.PURPOSE = purpose
    shutil.rmtree(out, ignore_errors=True)
    (out / "records").mkdir(parents=True)
    for r in recs:
        E.record(r)
    permission.add(out)
    print(ch, len(list((out / "records").glob("*.docx"))))
    print("unused links removed:", len(postclean.clean_all(out)))
