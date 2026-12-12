# -*- coding: utf-8 -*-
"""Green boxes for any SHCO chapter (same text rules as shco_mom/boxes.py, agreed by Mk on 11 Dec 2026)."""
import re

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
PAT = re.compile(r"(AAC|COP|MOM)\.(\d+)\.([a-z])")


def _codes(text):
    found = PAT.findall(text)
    if " to " in text and len(found) >= 2:
        ch, n, a = found[0]
        b = found[-1][2]
        return [f"{ch}.{n}.{chr(c)}" for c in range(ord(a), ord(b) + 1)]
    return [f"{ch}.{n}.{x}" for ch, n, x in found]


def _join(items):
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def factory(LEVELS, BOX1=None):
    def make(r):
        name, code, num, title, codes, shows, cols, example, refs = r
        shows = [shows] if isinstance(shows, str) else shows
        _k = re.match(r"^((?:AAC|COP|MOM)\.\d+_Record_\d+)", name)
        if BOX1 and _k and _k.group(1) in BOX1:
            shows = [BOX1[_k.group(1)]]
        t1 = " ".join(shows) + (" Whoever is responsible adds one new row each time it happens. The shaded row is a "
                                "worked example, for training only. Delete it when you start to use the record.")
        pairs = [f"{c}: {v}" for c, v in zip(cols, example) if v][:5]
        t2 = ("Look at the shaded example row. " + "; ".join(pairs) + ". This is a training example and is not real "
              "data. Write your own row in the same way.")
        groups = {}
        for c in _codes(codes):
            groups.setdefault(LEVELS[c], []).append(c)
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
        joined = "; ".join(parts)
        t3 = ("A written rule that is never checked is only a document. This record shows that the rule is followed. "
              + joined[0].upper() + joined[1:] + ". " + " ".join(meaning) + (" " + STAR if star else ""))
        return [("What is this record, in plain terms?", t1), ("A real example of when you would use this", t2),
                ("Why does NABH ask for this?", t3)]
    return make
