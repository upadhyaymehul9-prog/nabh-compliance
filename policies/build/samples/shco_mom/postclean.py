# -*- coding: utf-8 -*-
"""Remove hyperlink entries from a built .docx that no text uses (MOM only). Safe: keeps every link that is referenced."""
import re, shutil, zipfile
from pathlib import Path

def clean(path):
    path = Path(path)
    z = zipfile.ZipFile(path)
    names = z.namelist()
    used = set()
    for n in names:
        if n.startswith("word/") and n.endswith(".xml"):
            used |= set(re.findall(r'r:id="([^"]+)"', z.read(n).decode("utf8", "ignore")))
    rels_name = "word/_rels/document.xml.rels"
    rels = z.read(rels_name).decode("utf8")
    removed = 0
    def keep(m):
        nonlocal removed
        tag = m.group(0)
        if 'relationships/hyperlink"' in tag:
            rid = re.search(r'Id="([^"]+)"', tag).group(1)
            if rid not in used:
                removed += 1
                return ""
        return tag
    new = re.sub(r"<Relationship\b[^>]*/>", keep, rels)
    tmp = path.with_suffix(".tmp")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as out:
        for item in z.infolist():
            data = z.read(item.filename)
            if item.filename == rels_name:
                data = new.encode("utf8")
            out.writestr(item, data)
    z.close()
    shutil.move(tmp, path)
    return removed

def clean_all(root):
    return {str(p.name)[:40]: clean(p) for p in Path(root).rglob("*.docx")}
