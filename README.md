# Agent Asset Manager

**V1.1 · v1.1.0 · English / [简体中文](README.zh-CN.md)**

Lightweight, low-interference asset governance for coding and scientific AI agents: reuse before creating, update deliverables in place, clean task-owned temporary files to zero, protect research evidence and scientific precision, and converge cross-AI handoffs into minimal upload files. Core AAM installs as two plain-text Markdown files (or one plain-text Antigravity native plugin bundle) with **no background services, no global hooks, and no MCP servers**.

> **Work First · Reuse & In-Place · Anti-Slop Hygiene · Minimal AI Handoff · Safety by Default**

## What changes in a project?

| Situation | What to expect |
| --- | --- |
| Pure discussion or a one-line fix | Answer or edit directly and reply naturally once. Skip Skill loading, asset inventories, and boilerplate templates. |
| An expensive rerun or existing cache | Check provenance, input SHA-256, schema version, parameters, and independence requirements. Reuse when valid; recompute when stale or when independent verification is required. |
| Temporary helper scripts & `__pycache__` | Prefer in-memory one-liners and `python -B`. If a scratch file is needed, keep it outside the project tree and clean task-owned temp files to zero before finishing. |
| Iterative drafts & multi-file updates | Update deliverables and core scripts in place instead of leaving `*_v1` / `*_v2` / `*_final` sprawl that misleads later agent sessions. |
| Handoff to a remote / web AI | Prefer a zero-file prompt when sufficient; otherwise consolidate truth, small raw tables/configs, failure lessons, and constraints into **1 self-contained document** and list the exact minimal files to upload. |
| Unknown external files & research evidence | Read explicitly authorized task inputs normally; never auto-delete historical assets, failure diagnostics, negative controls, or independent review copies; never open unauthorized `.env` / token / key / `.cache` / unknown-owner files to inspect ownership or relevance. |

The **Rule** (`3,564 B`) stays in project instructions where supported. The **Skill** (`5,814 B`, `12.8%` smaller combined footprint than `v1.0.0`) loads on demand for complex wrap-up, reuse checks, cross-AI handoffs, and scoped read-only reviews. Both active texts are in Simplified Chinese; this English README is an overview, not an English Skill implementation. AAM maintenance is read-only and suggestion-only; preparing a handoff never grants external transfer permission.

## Try it in a disposable project

Choose one host and one scope. Check for existing copies first. Follow the [installation guide](docs/INSTALL.md) and verify SHA-256 hashes before starting a fresh session.

| Host | Start here | What to verify |
| --- | --- | --- |
| Antigravity | Install §2 · `antigravity-plugin/` (or `AGENTS.md` + Skill) | Single-unit plugin toggle (`rules/AGENTS.md` + `SKILL.md`). Keep global `~/.agents/skills/` synchronized to avoid mixed-version drift. |
| WorkBuddy | Install §3 · `.codebuddy/rules/` and Skill | Trust prompts and duplicate user-scope copies. In WorkBuddy 5.13.2, project rules under `.codebuddy/rules/` override user-scope V1, while `.workbuddy/skills/` was not discovered by the built-in `Skill` tool (verify `.codebuddy/skills/` or user-scope per edition). |
| Codex | Install §4 · `AGENTS.md` and Skill | Back up and append to existing instructions. Never delete your own `AGENTS.md`. |
| OmicOS | Install §5 · workspace Skill | Rescan the workspace. A higher-priority global Skill with the same name shadows the workspace copy. |

Try the [three synthetic examples](docs/USAGE_EXAMPLES.md), or run the optional, zero-dependency, read-only verifier (never installed automatically):

```powershell
# Quick link & workspace hygiene check (read-only)
python -I -B tools/verify_delivery.py --quick <target_dir> [deliverable_rel.md]

# Cross-host install & version-drift check (read-only)
python -I -B tools/verify_delivery.py --check-install [project_dir]
```

## Check the delivered result

Before handoff, verify key numbers, statistical qualifiers (`n`, `ddof`, degrees of freedom, scope limits), and conclusions directly against raw data or test output — a matching file list or `exit 0` never proves semantic accuracy. Reopen the saved deliverable, verify relative links, and confirm zero leftover task-owned temp files.

## Evidence and limits

- **v1.1.0 controlled trials (26 isolated blind runs on Windows)**: Across pure Q&A, 1-line fixes, selective cache reuse/recompute, authorized odd-extension inputs, complex multi-file deliveries, and remote web-AI handoffs on Antigravity (plus cross-host replication on WorkBuddy 5.13.2), the v1.1.0 text reduced combined `Rule + Skill` size by `12.8%` vs `v1.0.0`, eliminated self-referential byte-count loops, reduced remote AI manual upload sets from 3 files to 1 self-contained file, and kept 0 temp/`__pycache__` residue while preserving all negative controls and failure diagnostics.
- **Cross-host honesty**: Runtime trials in this release cover Antigravity and WorkBuddy 5.13.2 on Windows; Codex and OmicOS runtime loading of `v1.1.0` text remain format-compatible (`AGENTS.md` + `SKILL.md`) but not re-run in live sessions. No pure zero-AAM baseline was isolated on hosts carrying global `~/.agents/skills/`.
- **Soft constraint boundary**: AAM guides model behavior; the host and user enforce permissions. Indirect prompt injection and secret scanning remain out of scope for AAM text. Review contents before sharing. File copy/uninstall snippets are non-atomic and assume ordinary local paths (no symlinks/junctions/reparse points).

[Compatibility](COMPATIBILITY.md) · [Security](SECURITY.md) · [Changes](CHANGELOG.md) · [Install](docs/INSTALL.md) · [Uninstall](docs/UNINSTALL.md)

## License

[**AAM Noncommercial and Anthropic Exclusion License 1.0**](LICENSE) · Source-available · No OSI approval

Noncommercial personal, educational and research use is permitted subject to the license. Commercial use requires separate prior written permission. Anthropic and the related parties defined in §4 have **no general license or independent exploitation rights** under this license. Section 4 contains a **narrow, conditional exception for processing initiated by eligible independent users**; this is **not blanket permission** to use Claude, Claude Code, or Anthropic APIs. Users must review applicable provider terms and data controls before submitting AAM content, including any training, safety-review, or retention exceptions. Free redistribution requires the same terms, notices and dated changes. English governs.

**License scope:** This custom license is source-available, not OSI-approved open source. Separate rights under applicable law or platform agreements (including GitHub hosting terms) are not overridden by this license.

Copyright (c) 2026 YangZhen Lu
