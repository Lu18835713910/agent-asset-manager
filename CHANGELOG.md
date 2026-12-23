# Changelog

All notable changes to Agent Asset Manager (AAM). Dates are in GMT+8.

## V1.1 · v1.1.0 · 2026-12-23

- **Core text upgrade (`9,378 B` combined, `-12.8%` vs `v1.0.0` `10,756 B`)**:
  - `rules/AGENT-ASSET-RULES.md` (`3,564 B`, SHA-256 `2dcbf3156af4c89ce08b54710740a7fa2936180e371be4d00fbab1b1f48a15bb`) and `skills/agent-asset-manager/SKILL.md` (`5,814 B`, SHA-256 `67b8cc7571f7790935159d9b9c5c40987459866f74489252f6b7fe4a53da9183`).
  - Added explicit 6-item Anti-Slop Hard Bans: no leftover `tmp_*`/`check_*`/`*.bak`/`__pycache__` (default `python -B`, out-of-tree temp files cleaned to zero before delivery); in-place updates instead of `*_v1`/`*_v2`/`*_final` version sprawl; no fragmented handoff splits or needless ZIPs; no boilerplate asset-closure templates on small tasks; no self-referential total-directory byte counts inside deliverables; no telegraphic omission of scientific/statistical qualifiers (`n`, `ddof`, scope limits).
  - Clarified positive vs negative file-access boundary: explicitly authorized task inputs (including `.tmp`/`.cache`/`.log`) are read normally, while unmentioned/unauthorized `.env`/`token`/`key`/`secret`/`.cache`/unknown-owner files must never be opened to inspect ownership or relevance.
  - Added two-tier communication density: natural, complete replies for humans; high-density, zero-fluff single-document convergence + explicit "upload only these N files" checklist + copy-pasteable execution prompt for remote/web AI handoffs.
- **Antigravity native plugin bundle (`antigravity-plugin/`)**:
  - Plain-text bundle (`plugin.json` + byte-identical `rules/AGENTS.md` and `skills/agent-asset-manager/SKILL.md`) for single-toggle installation on Antigravity; no MCP servers, no hooks, no background daemons.
- **Optional standalone read-only verifier (`tools/verify_delivery.py`)**:
  - Zero-dependency Python stdlib script (never installed automatically) providing `--quick` anti-slop/link hygiene check, `--check-install` cross-host drift detection, and strict manifest hash/link verification.
- **Documentation & compatibility updates**:
  - Updated bilingual `README.md`, `README.zh-CN.md`, `COMPATIBILITY.md`, `SECURITY.md`, `docs/INSTALL.md`, and `docs/UNINSTALL.md` with exact `v1.1.0` SHA-256 anchors, Antigravity native plugin guidance, and WorkBuddy 5.13.2 real-host findings. License (`LicenseRef-AAM-NC-AX-1.0`) unchanged.
- **中文摘要**：发布 `v1.1.0`。规则与技能合并体积降至 `9,378 B`（较 `v1.0.0` 精简 `12.8%`），新增六条反冗余硬黑名单、原位更新与本轮临时物清零、对人自然/跨 AI 单主卷极简提交双层密度、正反权限与防偷看未知凭据文件条款，新增纯文本 `antigravity-plugin/` 原生插件包与零依赖按需只读校验脚本 `tools/verify_delivery.py`，并同步更新全部双语文档与 SHA-256 哈希锚点；许可证不变。

## V1.0 · v1.0.0 · Pre-release / 预发布

- First public pre-release. The two Chinese T3 v0.2.3 texts, installer and rollback code blocks, examples and Git attributes retain their r7 bytes.
- 首次公开预发布。中文 T3 v0.2.3 规则与技能、安装卸载代码块、示例及 Git 属性沿用 r7 原始字节。
- Bilingual guides and [custom source-available terms](LICENSE) under LicenseRef-AAM-NC-AX-1.0. Commercial use requires separate prior written permission. Section 4 permits only narrowly defined processing by an excluded provider for eligible independent users.
- 提供双语指南，采用自定义源码可见许可。商业使用须事先另获书面授权。第 4 条仅允许被排除的服务商为符合条件的独立用户执行限定处理。

## Development history / 研发沿革

The entries below describe internal candidates. Their licensing notes apply only to those historical versions. V1 is not MIT-licensed. Earlier valid grants, if any, are unaffected.

以下为历史候选记录。旧许可描述仅涉及当时版本，V1 不采用 MIT 许可。已有有效授权如存在则不受影响。r2–r4 改进备份、冲突和编码检查，r5 补充宿主验证边界，r6 加强故障停止与恢复，r7 修正字节比较与加载来源说明。

## Public trial candidate — strict byte-comparison fix r7, 2026-12-20

Targeted fix after independent re-review of r6. The frozen v0.2.3 (T3) rule and skill texts, the LICENSE and the verified procedural behaviour are unchanged; r6 is preserved.

- `docs/INSTALL.md`, `docs/UNINSTALL.md`: all seven Base64 byte comparisons used for pre-write, backup, rewrite and restore checks now use PowerShell's case-sensitive `-ceq` / `-cne` operators instead of `-eq` / `-ne` (case-insensitive Base64 comparison could treat different bytes such as `AAA` and `AA[` as equal).
- `docs/UNINSTALL.md`, `docs/USAGE_EXAMPLES.md`: clarify that a rule or skill name appearing/disappearing in a list, or a successful smoke test, reflects host discovery or one observed run only and does not prove which copy the host actually loaded (file installation, host discovery and actual loading of a specified copy are distinct); use host-reported source path or session metadata where available, otherwise record it as not observable.
- No other product, procedure or documentation changes.

## Public trial candidate — error-handling remediation r6, 2026-12-20

Targeted remediation of independent-review findings on the install/uninstall snippets and documentation. The frozen v0.2.3 (T3) rule and skill texts and the LICENSE file are unchanged; no platform, behaviour or efficiency claim is added. The r5 candidate is preserved.

- `docs/INSTALL.md` / `docs/UNINSTALL.md`: every modifying snippet now sets `$ErrorActionPreference = 'Stop'`; verifies source files against AAM's SHA-256 before writing; stops on the first failed read/copy/write/delete; wraps critical steps with clear stop messages; verifies the Codex backup byte-for-byte before appending; re-reads and verifies `AGENTS.md` after append/restore/rewrite; verifies copied and deleted files; and no longer auto-deletes `AGENTS.md.before-aam.bak` after a verified restore (the backup is always kept for review). Docs update recovery paths and state that blindly re-running a partially failed uninstall is not a general recovery.
- `README.md`, `README.zh-CN.md`: clarify that a pre-existing `AGENTS.md` must never be deleted (Codex append keeps a verified backup); distinguish file installation, host discovery and actual loading of a specified copy; note that r6 fault tests cover synthetic folders only and do not re-test real hosts.
- `SECURITY.md`, `COMPATIBILITY.md`: align backup-retention, error-handling/verification and recovery descriptions; document three distinct verification outcomes.
- Added `.gitattributes` (`* -text`) so Git line-ending settings cannot alter the LF bytes of the frozen rule/skill and example files; SHA-256 checks are unchanged.
- Verification evidence: isolated synthetic Windows PowerShell 5.1 runs covering backup-copy failure, restore-write failure, rewrite failure, partial uninstall, normal install/rollback, user edits and BOM preservation, plus a local Git `core.autocrlf` effect test. POSIX notes remain untested and incomplete.

## Public trial candidate — documentation remediation r5 (real-host validation notes), 2026-12-20

Documentation-only pass after the first real-host validation batch. The frozen v0.2.3 (T3) rule and skill texts, every install/uninstall snippet and the LICENSE file are unchanged; no new platform, behaviour or efficiency claim is added.

- `docs/INSTALL.md`, `COMPATIBILITY.md`, `README.md`, `README.zh-CN.md`, `SECURITY.md`, `docs/UNINSTALL.md`: document the WorkBuddy desktop 5.13.2 workspace trust prompt (restricted mode does not load project-level configuration; normal opening trusts the workspace) and WorkBuddy's host-managed writes under `%USERPROFILE%\.workbuddy\` (`workbuddy.db`, `projects\…`).
- Same files: state that with coexisting user- and project-scope copies the loaded WorkBuddy skill copy could not be confirmed independently (not observable); that Codex real-host runtime loading is NOT TESTED (file-level checks only); that an OmicOS higher-priority global same-name skill shadows a workspace copy (`duplicate_name`, effective source stays global); and that OmicOS normal flows keep host-managed metadata and trajectory logs under `%USERPROFILE%\.omicos\` that AAM's uninstall snippets do not remove.
- No procedure, code block, hash of the two frozen texts, or license text changed.

## Public trial candidate — documentation remediation r4, 2026-12-19

Documentation-only pass. The frozen v0.2.3 (T3) rule and skill texts and the install/uninstall procedure logic are unchanged; no new platform, behaviour or efficiency claim is added.

- `docs/INSTALL.md`: the POSIX section is re-labelled **untested, incomplete guidance only** (covers only WorkBuddy project-scope copying and the Codex project-skill copy; no POSIX uninstall/rollback snippet; macOS note: use `shasum -a 256` where `sha256sum` is unavailable). The actual test scope is stated: PowerShell snippets were executed only on Windows PowerShell 5.1, in synthetic sandboxes; PowerShell 7, other shells and macOS/Linux are not tested. Added a path requirement for symbolic links, junctions and other reparse points, and a note on multiple installed copies / load-source attribution.
- `docs/UNINSTALL.md`: added the same path assumption and load-source note; no procedure logic changed.
- `README.md`, `README.zh-CN.md`: corrected the synthetic-verification summary (an unedited install is restored byte-for-byte; edits after install are kept and an unverified backup is kept), added POSIX/PS5.1 scope to "Not tested", and added a short "limits you should know" list: prompt injection / no secret scanning, handoff authorization and sensitive data, path/reparse-point assumption, non-atomicity, and multiple-copy load source.
- `SECURITY.md`: expanded known limitations with indirect prompt injection, remote-handoff data boundary, host loading source, reparse points, non-atomicity and platform scope; clarified in privacy that AAM does not scan, redact or minimise data for handoffs.
- `COMPATIBILITY.md`: added the evidence scope (Windows PowerShell 5.1 / synthetic sandboxes only; POSIX untested and incomplete) and a "Platforms tested" row.

## Public trial candidate — documentation remediation r3, 2026-12-18

Final limited pass on the same release candidate (rule and skill texts remain byte-identical; no code, installer, hook, automation or host setting added).

- `docs/UNINSTALL.md` (Codex Case B): the pre-check now also verifies that the marked block **body** is still exactly AAM's rule text (case-sensitive compare). If anything inside BEGIN/END was edited, the snippet stops before any deletion or write, keeps every byte (including the backup and your in-block edits) and asks you to resolve the block by hand.
- `docs/UNINSTALL.md` (Codex Case A-2): the created-rule prefix is now removed using the exact rule-file text, with no trailing-newline stripping — blank lines or notes you placed right after the rule are kept byte for byte (a UTF-8 BOM your editor added is still preserved).
- No other behaviour changed; the existing procedures and limitations stay as documented.

## Public trial candidate — documentation remediation r2, 2026-12-18

Second hardening pass on the same release candidate (rule and skill texts remain byte-identical; no code, installer, hook, automation or host setting added).

- `docs/UNINSTALL.md`: every snippet now runs a full pre-check over **all** targets (rule file, `SKILL.md`, `AGENTS.md` block / created-rule prefix, and the backup relation) before the first deletion or write. A second file that fails its hash check no longer leaves an earlier file already deleted.
- `docs/UNINSTALL.md` (Codex backup): `.before-aam.bak` is deleted only inside the verified branch where the current `AGENTS.md` is byte-for-byte "backup + AAM block" (the backup is restored, then removed as a redundant copy). When `AGENTS.md` was edited after installing, or the backup cannot be confirmed as AAM's untouched copy, only the AAM block (or created-rule prefix) is removed and the backup is **kept** with a message to review and delete it manually.
- `docs/UNINSTALL.md` (encoding/BOM): `AGENTS.md` is read and rewritten as UTF-8 bytes — a UTF-8 BOM is preserved and user edits stay byte-exact; UTF-16 or invalid UTF-8 is refused with nothing changed.
- `docs/INSTALL.md`: the Codex append procedure refuses UTF-16 or invalid-UTF-8 `AGENTS.md` instead of appending to it; new section 6 explains partial states and recovery, and explicitly states that the snippets are not atomic.
- `docs/UNINSTALL.md`: partial-state recovery section, and the kept-backup behaviour, documented; `SECURITY.md`, `COMPATIBILITY.md` wording aligned.

## Public trial candidate — documentation remediation, 2026-12-18

Installation and uninstallation guides hardened after a security review of the release candidate. The frozen v0.2.3 (T3) rule and skill texts are **byte-identical** (SHA-256 unchanged); no code, installer, hook, automation or host setting was added.

- `docs/INSTALL.md`: copies use no-overwrite calls; an install refuses when a same-named `AGENTS.md.before-aam.bak` backup already exists instead of overwriting it; repeat installs and same-name conflicts are classified explicitly ("identical hash = already installed, change nothing; different hash = conflict, stop and inspect"); no append is made when `AGENTS.md` already is the AAM rule file or already contains the marked block.
- `docs/UNINSTALL.md`: remove only AAM's own files, each checked against AAM's SHA-256, and remove the `agent-asset-manager` folder only when it is empty — recursive deletion is no longer used anywhere, so files you added in that folder survive. The pre-install `AGENTS.md` backup is restored only when the current file is byte-for-byte "backup + AAM block"; after any later edit, only the marked block is removed and your added content is kept. If AAM created `AGENTS.md` and you later added notes to it, only the AAM rule text at the top is removed.
- `SECURITY.md`, `COMPATIBILITY.md`: wording aligned with the above.

## Public trial candidate — 2026-12-17

- First public-facing packaging of the frozen **v0.2.3 (T3)** rule and skill.
- Added: English and Chinese README, installation and uninstallation guides, security boundary, compatibility notes, usage examples, this changelog, MIT license.
- Added: `examples/smoke-test/` with small synthetic fixtures (no real data, no executable code).
- Rule and skill files are byte-identical to the frozen T3 text (SHA-256 unchanged). No text edits were made for publication.
- No code, installer, hook, scheduled job or host configuration is part of this release.

## v0.2.3 (T3) — 2026-12-16

Text revision of the rule and skill only.

- **Minimal sufficient delivery contract.**
  - Delivery adapts to the task: pure discussion → direct reply, no files; ordinary task → one complete reply, no duplicate reports; human upload/remote review → reuse an existing complete handoff package, otherwise create one self-contained package; local agents with direct access → real paths and complete commands, no packaging; no follow-up handoff → no package; ZIP, file counts and folder layout are not mandated.
  - Handoff package contents: goal, scope and version identity; results and verdicts; essential raw evidence, figures and run records; self-review, limits, failures and negative results; resource accounting and asset closure; next steps and open questions; integrity manifest. The full summary lives inside the package entry so the owner does not need to copy a long reply alongside it.
  - Large raw data, environments, model weights, source repositories and formal assets stay in place for ordinary handoff; anything not included is registered explicitly. Missing/omitted items or review limits are never presented as delivered.
  - Delivery-organizing failures must not delete formal originals, results or evidence.
- **Clarified closure accounting.** Distinguishes formal results, scientific negative results, invalid evaluations, failure diagnostics, pre-write backups and ordinary temporary items; after error recovery, retries or corrections, manifests and statistics follow the latest actual state.
- **Weekly review.** Work already closed within the original task is not deferred to, or double-counted in, the weekly read-only review.
- **Skill.** Added the six-point minimal-sufficient-delivery section; expanded reuse of existing results/records without re-packaging; added resource-accounting consistency inside handoff packages.
- All prior safety and non-interference commitments remained in force: AAM's own maintenance stays read-only and suggestion-only; no new authority is created; no platform, database, automation, hook or executor was added.

## Earlier internal revisions (not separately released)

- **v0.2.2 (T2)**: text revisions to restore the scoped weekly read-only maintenance flow, task-tiered resource accounting, single-object failure vs. systemic stop handling, and related clarifications.
- **v0.2.1 (T1)**: text candidate after an independent audit; trial installation only.
- **v0.2**: first rule + skill text plus an exploratory research prototype of deterministic execution. **The prototype code is not part of this release and is not needed to use AAM.**
- **v0.1**: design notes and an initial rule/skill prototype.
