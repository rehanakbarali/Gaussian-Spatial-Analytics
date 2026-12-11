# Apply outreach-alignment documentation patch

## Exact base and scope
- Repository: `rehanakbarali/Gaussian-Spatial-Analytics`
- Exact base `main` commit at audit: `31bae0139cec4a2c072c8f4502df3871b3fe773a`
- Suggested branch: `docs/outreach-research-alignment-2026-12-12`
- Keep PR #1 and PR #2 unchanged; both are diverged from current main and must not be merged as-is.
- Public GitHub connector used for this audit is read-only. Rehan must create/push the branch and PR.

## Files
- `README.md` — replacement landing page aligned to the outreach's finite-plane Gaussian-geometric research.
- `docs/RESEARCH_CHARTER.md` — revised primary research questions; preserves the three existing demonstrations as supporting work.
- `docs/RESEARCH_OVERVIEW.md`
- `docs/GEOMETRIC_MODEL.md`
- `docs/IDENTIFIABILITY_AND_LIMITATIONS.md`
- `docs/EXPERIMENT_PLAN.md`
- `docs/CLAIM_EVIDENCE_MATRIX.md`
- `research/ACTIVITY_LOG_APPEND_2026-12-12.md`
- `research/FINDINGS_LOG_APPEND_2026-12-12.md`
- `REVIEW_NOTES.md`

## Apply and review
1. Fetch and verify `main` at the exact base above. If it moved, stop and re-audit the changed files before applying.
2. Create the suggested branch from that exact commit.
3. Review all equations and code descriptions against the exact source. The public forward map is explicitly described in `docs/GEOMETRIC_MODEL.md`; do not imply that an inverse solver exists.
4. Replace the README and research charter with the supplied versions.
5. Add the five new research documents.
6. Append both log fragments to their canonical logs. Do not rewrite prior entries.
7. Regenerate `SHA256_MANIFEST.json` from the complete staged Git index. Do not copy any historical manifest hash. Example:

```bash
python - <<'PY'
import hashlib, json, subprocess
from pathlib import Path
paths = subprocess.check_output(
    ["git", "ls-files", "--cached", "-z"]
).decode("utf-8").split("\0")
files = {
    name: hashlib.sha256(Path(name).read_bytes()).hexdigest()
    for name in sorted(p for p in paths if p and p != "SHA256_MANIFEST.json")
}
Path("SHA256_MANIFEST.json").write_text(
    json.dumps({"algorithm": "SHA-256", "files": files}, indent=2) + "\n",
    encoding="utf-8",
)
PY
git add SHA256_MANIFEST.json
```

8. Verify the manifest has exactly one entry for every staged tracked file except itself; recompute every digest from staged bytes; confirm no missing or stale paths.
9. Run `git diff --cached --check` and inspect the complete diff.
10. Run the full existing unit suite. Record actual output, environment and limitations. Do not claim the test run in advance.
11. Open a separate draft PR against current `main`. Do not merge without explicit human review and authorization.

## Non-negotiable claim boundaries
- The public sampler is a candidate forward model, not an inverse reconstruction system.
- Do not claim identifiability, sample complexity, reconstruction advantage, general performance or application improvement without evidence.
- The 5,000-case result is a narrow private R-141 record, not a public GSA experiment, and is not independently replayable from the current private main tree.
- Do not assert source equivalence between public GSA and private USGF/GGC.
- Do not add private cryptographic specifications, entropy claims, key-generation details or security claims to the public repository.
- Preserve negative/mixed results and AI-assistance / contribution limitations.
- Keep academic outreach ON HOLD; no blanket corrective emails.
