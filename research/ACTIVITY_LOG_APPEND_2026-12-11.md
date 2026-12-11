## 2026-12-11 — SHA-256 manifest reconciliation on documentation review branch

| Date (UTC) | Investigator / actor | Activity | Evidence | Outcome | Limitations / assistance |
| --- | --- | --- | --- | --- | --- |
| 2026-12-11 | AI-assisted read-only repository audit | Recomputed SHA-256 for every non-manifest tracked file at `docs/academic-portfolio-review` HEAD `7150eec3acaaf0d25428abba1165663f8a13fbc9`. | Recursive Git tree; `SHA256_MANIFEST.json`; exact-ref file contents; `docs/MANIFEST_RECONCILIATION_2026-12-11.md`. | Verified 38 existing manifest hashes; added the hash for `APPLY_PATCH_README.md`; removed four stale manifest entries absent from the tracked tree. Replacement manifest covers all 39 non-manifest tracked files. | Read-only audit and proposed patch only. No push or merge performed. No tests or experiments run. Task 2 remains OPEN; Revision 3 remains separate and unadopted. |
