#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Put the new SHCO MOM chapter and the new AAC and COP records live.

Replaces 193 files in Supabase Storage:
  MOM: 9 policies, 9 SOPs, 58 records
  AAC: 35 records
  COP: 82 records
It only overwrites files that already exist under the same names. It deletes
nothing, changes no database rows and does not touch HCO.

Before it overwrites anything it saves a copy of every live file into
policies/build/_backup_shco_first3/<date and time>/ . If any copy fails, nothing
is uploaded.

Usage (from the repository folder):
  python policies\\build\\upload_shco_first3_new.py            back up the live files, then upload the new files
  python policies\\build\\upload_shco_first3_new.py restore    put the backed-up (earlier) files back

Needs SUPABASE_SERVICE_ROLE_KEY (or SUPABASE_SECRET_KEY).
"""
from __future__ import annotations

import json
import sys
import time
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

from upload_all_shco_masters import DOCX_CONTENT_TYPE, base_url, service_key

HERE = Path(__file__).resolve().parent
POLICY_BUCKET = "policy-masters-v2"
DOC_BUCKET = "shco-sop-record-v2"
BACKUP_ROOT = HERE / "_backup_shco_first3"
MARKER = "«Hospital Name»"
# chapter: (policies, SOPs, records)
EXPECTED = {"MOM": (9, 9, 58), "AAC": (0, 0, 35), "COP": (0, 0, 82)}


def plan() -> list[tuple[str, str, Path]]:
    """(bucket, storage path, local file) for every new file."""
    jobs: list[tuple[str, str, Path]] = []
    for chapter, (n_pol, n_sop, n_rec) in EXPECTED.items():
        folder = HERE / "sop_record_masters" / chapter
        entries = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
        sops = [e for e in entries if e["document_type"] == "sop"]
        recs = [e for e in entries if e["document_type"] == "record"]
        if len(recs) != n_rec:
            raise SystemExit(f"STOPPED: {chapter} has {len(recs)} records, expected {n_rec}")
        if n_sop and len(sops) != n_sop:
            raise SystemExit(f"STOPPED: {chapter} has {len(sops)} SOPs, expected {n_sop}")
        for n in range(1, n_pol + 1):
            name = f"{chapter}.{n}_v2_master.docx"
            jobs.append((POLICY_BUCKET, name, HERE / "masters" / name))
        for e in (sops if n_sop else []) + recs:
            jobs.append((DOC_BUCKET, f"{chapter}/{e['file']}", folder / e["file"]))

    if len(jobs) != 193:
        raise SystemExit(f"STOPPED: {len(jobs)} files in the plan, expected 193")
    for _, path, local in jobs:
        if not local.is_file():
            raise SystemExit(f"STOPPED: file not found for {path}")
        try:
            with zipfile.ZipFile(local) as z:
                text = "".join(z.read(n).decode("utf-8", "ignore") for n in z.namelist() if n.endswith(".xml"))
        except zipfile.BadZipFile:
            raise SystemExit(f"STOPPED: {local.name} is not a valid Word file")
        if MARKER not in text:
            raise SystemExit(f"STOPPED: no hospital name marker in {local.name}")
    return jobs


def request(method: str, url: str, key: str, data: bytes | None = None, extra: dict | None = None):
    headers = {"apikey": key, "Authorization": f"Bearer {key}"}
    headers.update(extra or {})
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
    except urllib.error.URLError as e:
        raise SystemExit(f"STOPPED: {e.reason}. Run the same command again.")


def download(bucket: str, path: str, key: str) -> bytes:
    status, raw = request("GET", f"{base_url()}/storage/v1/object/authenticated/{bucket}/{path}", key)
    if status != 200:
        raise SystemExit(f"STOPPED: could not back up {bucket}/{path}: HTTP {status}. Nothing was uploaded.")
    return raw


def upload(bucket: str, path: str, data: bytes, key: str) -> None:
    status, raw = request("PUT", f"{base_url()}/storage/v1/object/{bucket}/{path}", key, data,
                          {"Content-Type": DOCX_CONTENT_TYPE, "x-upsert": "true"})
    if status not in (200, 201):
        raise SystemExit(f"STOPPED at {path}: HTTP {status}: {raw[:300]!r}")


def main() -> int:
    args = sys.argv[1:]
    if args not in ([], ["restore"]):
        raise SystemExit("Use no word to upload the new files, or the word: restore")
    key = service_key()

    if args:  # restore
        runs = sorted(p for p in BACKUP_ROOT.glob("*") if p.is_dir()) if BACKUP_ROOT.is_dir() else []
        if not runs:
            raise SystemExit("STOPPED: no backup folder found")
        run = runs[-1]
        files = sorted(f for f in run.rglob("*.docx"))
        print(f"This will put the EARLIER files back from {run.name}: {len(files)} files.")
        if input("Type YES and press Enter to continue: ").strip() != "YES":
            print("Nothing was uploaded.")
            return 1
        for i, f in enumerate(files, 1):
            rel = f.relative_to(run).as_posix()
            bucket, path = rel.split("/", 1)
            upload(bucket, path, f.read_bytes(), key)
            print(f"{i}/{len(files)} {path}")
        print(f"Done. {len(files)} files put back.")
        return 0

    jobs = plan()
    print(f"All checks passed. This will put the NEW files live: {len(jobs)} SHCO files (MOM, AAC records, COP records).")
    print("First it saves a copy of every live file. If that fails, nothing is uploaded.")
    if input("Type YES and press Enter to continue: ").strip() != "YES":
        print("Nothing was uploaded.")
        return 1

    run = BACKUP_ROOT / time.strftime("%Y%m%d_%H%M%S")
    for i, (bucket, path, _) in enumerate(jobs, 1):
        dest = run / bucket / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(download(bucket, path, key))
        if i % 25 == 0 or i == len(jobs):
            print(f"backup {i}/{len(jobs)}")
    print(f"Backup saved in {run}")

    for i, (bucket, path, local) in enumerate(jobs, 1):
        upload(bucket, path, local.read_bytes(), key)
        print(f"{i}/{len(jobs)} {path}")
    print(f"Done. {len(jobs)} files uploaded. To undo, run the same command with the word: restore")
    return 0


if __name__ == "__main__":
    sys.exit(main())
