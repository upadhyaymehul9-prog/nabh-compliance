#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Upload the rewritten SHCO AAC and COP files (policies, SOPs, records).

Replaces 162 files in Supabase Storage. It only overwrites files that already
exist under the same names. It deletes nothing, changes no database rows and
does not touch HCO.

Usage (from the repository folder):
  python policies\\build\\upload_shco_aac_cop_new.py            upload the new files
  python policies\\build\\upload_shco_aac_cop_new.py restore    put the earlier files back

Needs SUPABASE_SERVICE_ROLE_KEY (or SUPABASE_SECRET_KEY).
"""
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

from upload_all_shco_masters import DOCX_CONTENT_TYPE, base_url, service_key

HERE = Path(__file__).resolve().parent
POLICY_BUCKET = "policy-masters-v2"
DOC_BUCKET = "shco-sop-record-v2"
# chapter: (policies, SOPs + records)
EXPECTED = {"AAC": (8, 46), "COP": (13, 95)}


def plan(restore: bool) -> list[tuple[str, str, Path]]:
    """(bucket, storage path, local file) for every file to upload."""
    jobs = []
    for chapter, (n_policies, n_docs) in EXPECTED.items():
        new = HERE / "samples" / f"shco_{chapter.lower()}" / "out"
        old = HERE / "sop_record_masters" / chapter

        policy_dir = HERE / "masters" if restore else new / "policies"
        policies = sorted(policy_dir.glob(f"{chapter}.*_v2_master.docx"))
        if len(policies) != n_policies:
            raise SystemExit(f"STOPPED: {chapter} has {len(policies)} policies, expected {n_policies}")
        jobs += [(POLICY_BUCKET, f.name, f) for f in policies]

        entries = json.loads((old / "manifest.json").read_text(encoding="utf-8"))
        if len(entries) != n_docs:
            raise SystemExit(f"STOPPED: {chapter} list has {len(entries)} documents, expected {n_docs}")
        for entry in entries:
            name = entry["file"]
            if restore:
                local = old / name
            else:
                folder = "sops" if entry["document_type"] == "sop" else "records"
                local = new / folder / Path(name).name
            jobs.append((DOC_BUCKET, f"{chapter}/{name}", local))

    for _, path, local in jobs:
        if not local.is_file():
            raise SystemExit(f"STOPPED: file not found for {path}")
        if not restore:
            with zipfile.ZipFile(local) as z:
                if "«Hospital Name»" not in z.read("word/document.xml").decode("utf-8"):
                    raise SystemExit(f"STOPPED: no hospital name marker in {local.name}")
    return jobs


def upload(bucket: str, path: str, local: Path, key: str) -> None:
    req = urllib.request.Request(
        f"{base_url()}/storage/v1/object/{bucket}/{path}",
        data=local.read_bytes(),
        headers={
            "apikey": key,
            "Authorization": f"Bearer {key}",
            "Content-Type": DOCX_CONTENT_TYPE,
            "x-upsert": "true",
        },
        method="PUT",
    )
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            status, raw = resp.status, resp.read()
    except urllib.error.HTTPError as e:
        status, raw = e.code, e.read()
    except urllib.error.URLError as e:
        raise SystemExit(f"STOPPED at {path}: {e.reason}. Run the same command again.")
    if status not in (200, 201):
        raise SystemExit(f"STOPPED at {path}: HTTP {status}: {raw[:400]!r}")


def main() -> int:
    args = sys.argv[1:]
    if args not in ([], ["restore"]):
        raise SystemExit("Use no word to upload the new files, or the word: restore")
    restore = bool(args)

    jobs = plan(restore)
    key = service_key()
    what = "the EARLIER files (undo)" if restore else "the NEW files"
    print(f"All checks passed. This will put {what} live: {len(jobs)} SHCO AAC and COP files.")
    if input("Type YES and press Enter to continue: ").strip() != "YES":
        print("Nothing was uploaded.")
        return 1

    for i, (bucket, path, local) in enumerate(jobs, 1):
        upload(bucket, path, local, key)
        print(f"{i}/{len(jobs)} {path}")
    print(f"Done. {len(jobs)} files uploaded.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
