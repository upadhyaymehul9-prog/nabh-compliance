# -*- coding: utf-8 -*-
"""Adds a "where" column to MOM records where the place matters (agreed by Mk, 11 Dec 2026).

Kinds of place in the hospital: main pharmacy, emergency kit or trolley, procedure-room kit, ward stock,
other stores and areas. Applied by build_mom.py to the record tuples before they are built.
"""
# record number key -> list of ("insert", after_column, new_column, example_value) or ("rename", old, new)
EDITS = {
    "MOM.1_Record_01": [("insert", "Service it supports",
                         "Where stocked (main pharmacy, emergency kit, procedure-room kit, ward stock, other)",
                         "Main pharmacy and procedure-room kit")],
    "MOM.1_Record_04": [("insert", "Medicine and amount", "Store or kit taken from", "Night stock cupboard")],
    "MOM.2_Record_07": [("insert", "Medicine and batch", "Where found (store, kit or ward)", "Ward 2 stock")],
    "MOM.5_Record_01": [("insert", "Patient ID", "Dispensed from (pharmacy or other point)", "Main pharmacy")],
    "MOM.5_Record_02": [("insert", "Stock found in wards", "Stock found in kits and other stores",
                         "2 strips in emergency kit")],
    "MOM.5_Record_03": [("rename", "Area (pharmacy or ward)",
                         "Area (pharmacy, ward, emergency kit or procedure-room kit)")],
    "MOM.6_Record_01": [("rename", "Ward", "Ward or area")],
    "MOM.6_Record_02": [("rename", "Ward", "Ward or area")],
    "MOM.6_Record_03": [("rename", "Ward", "Ward or area")],
    "MOM.6_Record_06": [("rename", "Ward", "Ward or area")],
    "MOM.6_Record_04": [("insert", "Patient ID", "Ward or area", "Ward 2")],
    "MOM.6_Record_05": [("insert", "Patient ID", "Ward or area", "Ward 2")],
    "MOM.6_Record_10": [("insert", "Patient ID", "Ward or area", "Ward 2")],
    "MOM.7_Record_03": [("insert", "Patient ID", "Ward or area", "Ward 2")],
    "MOM.8_Record_03": [("insert", "Date and time", "Store or area (for example main store, theatre, labour room)",
                         "Main store")],
    "MOM.8_Record_06": [("insert", "Date found", "Register or area", "Main store")],
    "MOM.9_Record_01": [("insert", "Checks passed (yes or no)", "Stored in", "Implant store")],
    "MOM.9_Record_03": [("insert", "Surgeon", "Where implanted (theatre or room)", "OT 1")],
}


def apply(records):
    out, used = [], set()
    for rec in records:
        name, code, num, title, codes, shows, cols, example, refs = rec
        key = name[:15] if name[:15] in EDITS else None
        if key is None:
            out.append(rec)
            continue
        cols, example = list(cols), list(example)
        for e in EDITS[key]:
            if e[0] == "insert":
                i = next(i for i, c in enumerate(cols) if c.startswith(e[1])) + 1
                cols.insert(i, e[2])
                example.insert(i, e[3])
            else:
                i = next(i for i, c in enumerate(cols) if c == e[1])
                cols[i] = e[2]
        used.add(key)
        out.append((name, code, num, title, codes, shows, cols, example, refs))
    assert used == set(EDITS), set(EDITS) - used
    return out
