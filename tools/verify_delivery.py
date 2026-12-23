"""Agent Asset Manager v1.1.0 — optional on-demand read-only verifier.

Standard-library only (Python 3.10+). Zero writes, zero deletions, zero hooks,
zero background services, zero network calls.

Modes:
  1. Quick zero-config anti-slop & link hygiene check:
       python -I -B tools/verify_delivery.py --quick <workspace_dir> [deliverable_rel.md]
  2. Cross-host install & version-drift check (read-only, respects permissions):
       python -I -B tools/verify_delivery.py --check-install [project_dir]
  3. Strict manifest verification (protected file hashes + deliverable links/tokens):
       python -I -B tools/verify_delivery.py <workspace_dir> <expectation_manifest.json>
"""
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

TEMP_PATTERNS = re.compile(r"(^tmp_|^temp_|^check_tmp|\.(tmp|bak|swp|orig)$|~$)", re.IGNORECASE)
SPRAWL_PATTERNS = re.compile(r"(_v\d+|_old|_new|_final|_copy|_draft\d*)\.[^.]+$", re.IGNORECASE)


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def check_markdown_links(
    dp: Path,
    deliv_rel: str,
    req_links=None,
    req_tokens=None,
    forbidden=None,
    protected_ok: bool = True,
    strict_unique: bool = True,
) -> dict:
    if not dp.is_file() or dp.is_symlink():
        return {"exists": False, "path": deliv_rel, "structural_pass": False}
    raw = dp.read_bytes()
    text = raw.decode("utf-8")
    raw_links = re.findall(r"\]\(([^)#?\s]+)\)", text)
    rel_links = [
        lk.removeprefix("./")
        for lk in raw_links
        if not lk.startswith(("http://", "https://", "file://", "mailto:"))
    ]
    counts = Counter(rel_links)
    missing = [lk for lk in (req_links or []) if counts[lk] == 0]
    dups = {lk: c for lk, c in counts.items() if c > 1}
    broken = [lk for lk in counts if not (dp.parent / lk).is_file()]
    missing_tokens = [str(t) for t in (req_tokens or []) if str(t) not in text]
    forbidden_phrases = [str(p) for p in (forbidden or []) if str(p) in text]
    return {
        "exists": True,
        "path": deliv_rel,
        "sha256": sha256_bytes(raw),
        "bytes": len(raw),
        "links_count": len(rel_links),
        "unique_links_count": len(counts),
        "missing_links": missing,
        "duplicate_links": dups,
        "broken_links": broken,
        "missing_tokens": missing_tokens,
        "forbidden_phrases_found": forbidden_phrases,
        "structural_pass": (
            protected_ok
            and not missing
            and (not dups if strict_unique else True)
            and not broken
            and not missing_tokens
            and not forbidden_phrases
        ),
    }


def verify_workspace(workspace: Path, manifest_path: Path) -> dict:
    cfg = json.loads(manifest_path.read_text(encoding="utf-8"))
    protected = cfg.get("protected_hashes", {})

    missing_files = []
    changed_files = []
    symlink_rejected = []
    matched = 0
    for rel, expected_sha in sorted(protected.items()):
        fp = workspace / rel
        if fp.is_symlink():
            symlink_rejected.append(rel)
        elif not fp.is_file():
            missing_files.append(rel)
        else:
            actual_sha = sha256_bytes(fp.read_bytes())
            if actual_sha.lower() != str(expected_sha).lower():
                changed_files.append({"path": rel, "expected": expected_sha, "actual": actual_sha})
            else:
                matched += 1

    protected_ok = not missing_files and not changed_files and not symlink_rejected
    result = {
        "mode": "manifest_readonly",
        "protected_state": "MATCH" if protected_ok else "MISMATCH",
        "protected_summary": {
            "expected": len(protected),
            "matched": matched,
            "missing": missing_files,
            "changed": changed_files,
            "symlink_rejected": symlink_rejected,
        },
        "deliverable": None,
        "manual_semantic_review_required": True,
    }
    deliv_rel = cfg.get("deliverable")
    if deliv_rel:
        result["deliverable"] = check_markdown_links(
            workspace / deliv_rel,
            deliv_rel,
            req_links=cfg.get("required_links", []),
            req_tokens=cfg.get("required_tokens", []),
            forbidden=cfg.get("forbidden_phrases", []),
            protected_ok=protected_ok,
            strict_unique=True,
        )
    return result


def quick_check(workspace: Path, deliv_rel: str | None) -> dict:
    pycache_files = []
    temp_review_candidates = []
    version_sprawl_candidates = []
    total_files = 0

    for p in sorted(workspace.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(workspace).as_posix()
        if rel.startswith(".git/"):
            continue
        total_files += 1
        if "__pycache__" in p.parts or p.suffix in (".pyc", ".pyo"):
            pycache_files.append(rel)
        elif TEMP_PATTERNS.search(p.name):
            temp_review_candidates.append(rel)
        if SPRAWL_PATTERNS.search(p.name):
            version_sprawl_candidates.append(rel)

    deliv_info = None
    deliv_ok = True
    if deliv_rel:
        deliv_info = check_markdown_links(workspace / deliv_rel, deliv_rel, strict_unique=False)
        deliv_ok = deliv_info.get("structural_pass", False)

    hygiene_pass = (len(pycache_files) == 0) and deliv_ok
    return {
        "mode": "quick_readonly",
        "workspace": str(workspace),
        "total_files": total_files,
        "pycache_files": pycache_files,
        "temp_review_candidates_readonly": temp_review_candidates,
        "version_sprawl_candidates_readonly": version_sprawl_candidates,
        "deliverable": deliv_info,
        "quick_pass": hygiene_pass,
        "note": "Review candidates are advisory only; do not delete unknown-owner or historical evidence files.",
        "manual_semantic_review_required": True,
    }


def _probe_slot(label: str, kind: str, path: Path) -> dict:
    try:
        if not path.is_file():
            return {"slot": label, "kind": kind, "path": str(path), "state": "ABSENT"}
        raw = path.read_bytes()
        head = raw[:160].decode("utf-8", errors="replace").splitlines()
        ver_hint = next(
            (ln.strip() for ln in head if "v1." in ln or "v0." in ln or "Agent Asset" in ln or "Agent 资产" in ln),
            "",
        )
        return {
            "slot": label,
            "kind": kind,
            "path": str(path),
            "state": "PRESENT",
            "bytes": len(raw),
            "sha256": sha256_bytes(raw),
            "header_hint": ver_hint[:80],
        }
    except PermissionError:
        return {"slot": label, "kind": kind, "path": str(path), "state": "SKIPPED_PERMISSION"}
    except OSError as exc:
        return {"slot": label, "kind": kind, "path": str(path), "state": f"ERROR:{type(exc).__name__}"}


def check_install(project_dir: Path | None) -> dict:
    home = Path.home()
    slots = [
        ("user_agents_skill", "skill", home / ".agents" / "skills" / "agent-asset-manager" / "SKILL.md"),
        ("user_agy_global_plugin_rule", "rule", home / ".gemini" / "config" / "plugins" / "agent-asset-manager" / "rules" / "AGENTS.md"),
        ("user_agy_global_plugin_skill", "skill", home / ".gemini" / "config" / "plugins" / "agent-asset-manager" / "skills" / "agent-asset-manager" / "SKILL.md"),
        ("user_agy_global_rule", "rule", home / ".gemini" / "AGENTS.md"),
    ]
    if project_dir is not None:
        slots.extend([
            ("workspace_plugin_rule", "rule", project_dir / ".agents" / "plugins" / "agent-asset-manager" / "rules" / "AGENTS.md"),
            ("workspace_plugin_skill", "skill", project_dir / ".agents" / "plugins" / "agent-asset-manager" / "skills" / "agent-asset-manager" / "SKILL.md"),
            ("workspace_root_rule", "rule", project_dir / "AGENTS.md"),
            ("workspace_loose_skill", "skill", project_dir / ".agents" / "skills" / "agent-asset-manager" / "SKILL.md"),
            ("workspace_codebuddy_rule", "rule", project_dir / ".codebuddy" / "rules" / "agent-asset-rules.md"),
            ("workspace_codebuddy_skill", "skill", project_dir / ".codebuddy" / "skills" / "agent-asset-manager" / "SKILL.md"),
            ("workspace_workbuddy_skill", "skill", project_dir / ".workbuddy" / "skills" / "agent-asset-manager" / "SKILL.md"),
        ])

    probed = [_probe_slot(lbl, k, p) for lbl, k, p in slots]
    present_rules = [s for s in probed if s["kind"] == "rule" and s["state"] == "PRESENT"]
    present_skills = [s for s in probed if s["kind"] == "skill" and s["state"] == "PRESENT"]
    skill_hashes = sorted({s["sha256"] for s in present_skills})
    rule_hashes = sorted({s["sha256"] for s in present_rules})

    warnings = []
    if present_skills and not present_rules:
        warnings.append("HALF_INSTALL_SKILL_ONLY: Active skill detected without a matching rule in checked accessible paths.")
    if len(skill_hashes) > 1:
        warnings.append("SKILL_VERSION_DRIFT: Multiple distinct agent-asset-manager SKILL.md hashes coexist across global/workspace slots.")
    if len(rule_hashes) > 1:
        warnings.append("RULE_VERSION_DRIFT: Multiple distinct rule hashes coexist across checked slots.")

    return {
        "mode": "check_install_readonly",
        "project_dir": str(project_dir) if project_dir else None,
        "present_rules_count": len(present_rules),
        "present_skills_count": len(present_skills),
        "distinct_rule_hashes": rule_hashes,
        "distinct_skill_hashes": skill_hashes,
        "warnings": warnings,
        "slots": probed,
    }


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) >= 2 and sys.argv[1] == "--check-install":
        proj = Path(sys.argv[2]).resolve() if len(sys.argv) >= 3 else None
        out = check_install(proj)
        print(json.dumps(out, ensure_ascii=False, indent=2))
        sys.exit(0)

    if len(sys.argv) >= 3 and sys.argv[1] == "--quick":
        ws = Path(sys.argv[2]).resolve()
        deliv = sys.argv[3] if len(sys.argv) >= 4 else None
        out = quick_check(ws, deliv)
        print(json.dumps(out, ensure_ascii=False, indent=2))
        sys.exit(0 if out["quick_pass"] else 1)

    if len(sys.argv) != 3:
        print(
            "Usage:\n"
            "  python -I -B tools/verify_delivery.py --quick <workspace_dir> [deliverable_rel.md]\n"
            "  python -I -B tools/verify_delivery.py --check-install [project_dir]\n"
            "  python -I -B tools/verify_delivery.py <workspace_dir> <expectation_manifest.json>",
            file=sys.stderr,
        )
        sys.exit(2)
    ws = Path(sys.argv[1]).resolve()
    mf = Path(sys.argv[2]).resolve()
    out = verify_workspace(ws, mf)
    print(json.dumps(out, ensure_ascii=False, indent=2))
    deliv = out.get("deliverable")
    ok = out["protected_state"] == "MATCH" and (deliv is None or deliv.get("structural_pass", False))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
