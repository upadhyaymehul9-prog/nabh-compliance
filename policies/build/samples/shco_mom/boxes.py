# -*- coding: utf-8 -*-
"""The three green boxes at the top of every MOM record (agreed by Mk, 11 Dec 2026).

Box 1 says what the record is, in plain words (from the record's own text).
Box 2 gives a real example (from the worked example row).
Box 3 says why NABH asks: the level (CORE, Commitment, Achievement), the asterisk, and what they mean.
Level meanings are our own words, from the NABH SHCO 3rd Edition, "Core standard", "Levels" and the
asterisk note in the front section.
"""
import importlib
import re

LEVELS = {}
for _n in range(1, 10):
    _m = importlib.import_module(f"m{_n}")
    for _code, _lvl, *_ in getattr(_m, f"P{_n}")["req"]:
        LEVELS[_code] = _lvl

MEANING = {
    "CORE": "A CORE point is something a hospital must have in place to keep care and people safe. NABH "
            "checks CORE points in every assessment.",
    "Commitment": "A Commitment point is checked at the final assessment (the main on-site assessment for "
                  "accreditation) and is the base for accreditation.",
    "Achievement": "An Achievement point is checked at surveillance (a follow-up check by NABH after "
                   "accreditation is given) and counts towards keeping the accreditation.",
    "Excellence": "An Excellence point is checked at re-accreditation (the full assessment done again to renew "
                  "accreditation).",
}
STAR = ("An asterisk means NABH asks for written system documentation for this point. This record is part of the "
        "proof that the written steps are followed in real work.")


def _codes(text):
    found = re.findall(r"MOM\.(\d)\.([a-i])", text)
    if " to " in text and len(found) >= 2:
        n, a = found[0]
        b = found[-1][1]
        return [f"MOM.{n}.{chr(c)}" for c in range(ord(a), ord(b) + 1)]
    return [f"MOM.{n}.{x}" for n, x in found]


def _join(items):
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def make(r):
    name, code, num, title, codes, shows, cols, example, refs = r
    # Box 1
    t1 = " ".join(shows) + (" Whoever is responsible adds one new row each time it happens. The shaded row is a "
                            "worked example, for training only. Delete it when you start to use the record.")
    # Box 2
    pairs = [f"{c}: {v}" for c, v in zip(cols, example) if v][:5]
    t2 = ("Look at the shaded example row. " + "; ".join(pairs) + ". This is a training example and is not real "
          "data. Write your own row in the same way.")
    # Box 3
    groups = {}
    for c in _codes(codes):
        lvl = LEVELS[c]
        groups.setdefault(lvl, []).append(c)
    parts, meaning, star = [], [], False
    for lvl, cs in groups.items():
        base = lvl.rstrip("*")
        starred = lvl.endswith("*")
        star = star or starred
        verb = "is" if len(cs) == 1 else "are"
        parts.append(f"{_join(cs)} {verb} " + (("an " if base in ("Achievement", "Excellence") else "a ") if len(cs) == 1 else "") + base + " point" +
                     ("" if len(cs) == 1 else "s") + (" with an asterisk" if starred else ""))
        if MEANING[base] not in meaning:
            meaning.append(MEANING[base])
    t3 = ("A written rule that is never checked is only a document. This record shows that the rule is followed. "
          + "; ".join(parts)[0].upper() + "; ".join(parts)[1:] + ". " + " ".join(meaning) + (" " + STAR if star else ""))
    return [("What is this record, in plain terms?", t1), ("A real example of when you would use this", t2),
            ("Why does NABH ask for this?", t3)]
