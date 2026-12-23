# Security Boundary · 安全边界

## Before relying on a check · 如何判断检查结果

A matching file list cannot establish that a report interprets the data correctly. Reopen the delivered version and check important claims against the source. Missing events, timeouts and failed reads leave the relevant checks unverified. A successful process exit alone is insufficient.

For optional integrations, keep the expected scope outside the producing model. Do not accept arbitrary paths from tool calls. Avoid following links or reopening an unchecked replacement. Keep credentials, session stores, traces and backups out of shared packages. Use the host’s normal trust controls.

清单一致不能证明结论正确。回读实际交付版本，用原始依据复核关键结论。无事件、超时或读取失败时，将对应项目标为未核实。进程退出成功不能单独证明任务完成。

可选集成应由独立调用方确定预期范围，拒绝工具传入的任意路径，防止跟随链接或重新打开未经核验的替换文件。凭据、会话库、运行轨迹及备份不随包外发。保留宿主正常信任机制。

使用前先检查任务授权、项目内容、宿主权限和[许可](LICENSE)。AAM 不提供沙箱。请勿在公开问题中上传私人资料。


This document states exactly what AAM is, what it asks an agent to do, what it does **not** do, and what you still need to handle yourself.

## 1. AAM is a soft constraint, not a security control · 1. 模型软约束

规则可能被忽略、截断或被其他指令覆盖。权限隔离、审批、备份和恢复仍由用户及宿主负责。高风险动作必须有独立的授权和技术保护。


AAM is text: one short rule file and one optional skill file. It shapes how a language model *tends* to behave when it plans reuse, wrap-up, handoff and review. It cannot enforce anything.

> **AAM is a model-behavior soft constraint. It is not an operating-system, sandbox, permission or access-control mechanism, and it cannot guarantee compliance.**

Keep using sandboxing, approval prompts, least-privilege accounts, version control, backups and host permission settings. Do not rely on AAM as the only safeguard before irreversible operations. If a task needs guaranteed, auditable cleanup, use a deterministic tool that separates scan → plan → explicit approval → reversible action.

## 2. What the text commits to · 2. 规则承诺

维护只读，只给建议。已有授权的原任务可正常创建、修改及收尾。保护正式成果、失败证据、独立副本、共享资源和写前备份。不能仅凭同哈希、闲置或无明显引用删除文件。消费者不明先保留，系统性异常停止维护。


The v1.1.0 rule and skill state, among other things:

- **AAM's own maintenance is read-only and suggestion-only.** It never adds, expands, replaces or presumes authorization, and it never deletes, quarantines, migrates, uploads, compresses, replaces or otherwise disposes of historical assets.
- **No permission shortcuts.** When a tool is missing or access is denied: keep the object, do not elevate privileges, do not change ACLs, do not stop processes, do not change configuration.
- **Task authorization is respected.** Work already authorized in the original task (creating and modifying its own files, running its normal computations, cleaning its own ordinary temporary files) proceeds normally. AAM does not require re-asking for what is already covered, and does not grant itself new authority.
- **Protection first.** Originals, formal results, scientific negative results, invalid evaluations, failure diagnostics, pre-write backups, independent review copies, shared dependencies, active working directories, transmission-in-progress files and high-recovery-cost assets are to be preserved. Same content hash never authorizes deletion; not finding a reference never proves nobody uses something.
- **Bounded failure handling.** A single object failure may be skipped and recorded only if the risk is isolated; systemic anomalies stop maintenance; maintenance failure must not block the original task's delivery.
- **Weekly review is read-only and scoped.** It uses the previous record, stays within the authorized scope, and produces suggestions only. It does not register schedules, monitors or background services.

## 3. What installing AAM never does · 3. 安装影响

复制文本或追加标记块，不安装运行时、守护程序、钩子和计划任务。宿主可能写入自身状态。复制前审阅所有将被加载的文本。


- No hooks, MCP servers, daemons, or scheduled/automated jobs are installed or registered. Core installation remains plain-text Markdown (`rules/AGENT-ASSET-RULES.md` + `skills/agent-asset-manager/SKILL.md`, or the plain-text `antigravity-plugin/` bundle containing only those two files plus `plugin.json`). The repository also includes an optional, zero-dependency, read-only script (`tools/verify_delivery.py`) that is never installed automatically and runs only when explicitly invoked by the user.
- No host setting is rewritten: no `config.toml`, `settings.json`, sandbox mode, approval policy, permission prompt, environment variable or registry value is touched by AAM's own files. (One optional advanced OmicOS global setup in [COMPATIBILITY.md](COMPATIBILITY.md) involves a user-chosen environment variable; that is your change, done explicitly by you, and is not required for project/workspace scope.)
- Hosts may create their own workspace, trust, session or trajectory records when you open or use a project (WorkBuddy writes under `%USERPROFILE%\.workbuddy\`; OmicOS writes under `%USERPROFILE%\.omicos\`; see [COMPATIBILITY.md](COMPATIBILITY.md)). Those are host-managed, not written by AAM's instructions, and are not removed by the uninstall snippets.
- No network access, telemetry, analytics, accounts or credentials are involved.
- No existing file is overwritten. Installation is a copy that refuses to proceed when the destination already exists.
- The documented steps check their targets before changing anything, verify source hashes, backups, rewritten/restored bytes and each deletion, and stop before the next change on a failed read/copy/write/delete or failed verification; they are still ordinary file operations, **not a transaction**: an interrupted run or an I/O error can leave a partial state, and completed steps are not rolled back automatically (see `docs/INSTALL.md` section 6 and `docs/UNINSTALL.md` section 7 for the documented recovery). No atomicity is claimed.

## 4. Context cost and footprint · 4. 上下文与文件成本

规则占 3,564 字节，Skill 占 5,814 字节（较 v1.0.0 合计精简 12.8%）。实际上下文占用取决于宿主。安装可能生成备份。写入不是事务，失败后核对当前文件，保留用户修改和必要诊断。


Installing adds **9,378 bytes** of text (rule 3,564 bytes + skill 5,814 bytes, `12.8%` smaller than `v1.0.0`).

- The rule file is loaded into every session where it applies. In token terms this is a small but non-zero recurring cost.
- The skill's full body (5,814 bytes) is loaded only when the host selects the skill; its short description appears in the skill list.
- Removal pre-checks every target before the first deletion or write: rule file and `SKILL.md` must match AAM's SHA-256, the appended Codex block body must still equal AAM's exact rule text (any edit inside the block stops the snippet with nothing changed), and the skill folder is removed only if it is empty — never recursively. A pre-install `AGENTS.md` backup is restored only when the file is still byte-for-byte that backup plus AAM's block, and the backup is **always kept** for you to review and delete yourself (including after a verified restore — it is never auto-deleted); after an edit (or when the backup cannot be confirmed as AAM's untouched copy) only the AAM block is removed, your edits stay (a UTF-8 BOM is preserved; UTF-16 / non-UTF-8 files are refused with nothing changed) and the backup is kept (see [docs/UNINSTALL.md](docs/UNINSTALL.md)).

## 5. Supply-chain integrity · 5. 来源完整性

复制前后按下方 SHA-256 核验。Git 属性禁用自动换行转换，仍应注意编辑器改写。哈希不符时停止。哈希匹配只能核对内容，不能替代对来源的信任。


Verify what you copy against these `v1.1.0` LF SHA-256 hashes:

```text
2dcbf3156af4c89ce08b54710740a7fa2936180e371be4d00fbab1b1f48a15bb  rules/AGENT-ASSET-RULES.md
67b8cc7571f7790935159d9b9c5c40987459866f74489252f6b7fe4a53da9183  skills/agent-asset-manager/SKILL.md
5f121a8ea47bd51905ba931e74bdb9061abeff2ce629eca10596407b773695a8  antigravity-plugin/plugin.json
2ef6667e8818aa8bc4b153fb1e5ece915693841bf65a0226316229aeb5086f22  tools/verify_delivery.py
```

`antigravity-plugin/rules/AGENTS.md` and `antigravity-plugin/skills/agent-asset-manager/SKILL.md` are byte-identical to `rules/AGENT-ASSET-RULES.md` and `skills/agent-asset-manager/SKILL.md` respectively.

After copying, compare the SHA-256 of the installed files with the values above (for example `Get-FileHash -Algorithm SHA256 <file>` in PowerShell or `sha256sum <file>` on POSIX). If they differ, stop and investigate before using the host. The repository's `.gitattributes` (`* -text`) tells Git not to convert line endings, so fixed-hash files and example files keep their original LF bytes under any `core.autocrlf` setting; it does not relax any hash check.

Upstream host names (Codex, WorkBuddy, OmicOS and others) are referenced for compatibility only. AAM is not affiliated with or endorsed by their vendors.

## 6. Privacy and data handling · 6. 隐私与服务条款

AAM 不扫描或脱敏秘密。交接材料只包含授权范围内的必要内容。打包不授权外发。宿主可能发送会话上下文或保留日志，安装前核对设置。

依据许可第 4 条，独立用户须先核实适用服务条款、数据处理方式与设置，在可行时关闭可选模型改进。反馈、安全审查和留存例外仍可能适用。不得授权独立训练或产品开发。无法合理满足条件时勿提交。使用付费工具本身不决定任务的商业性质。


- AAM stores no data, collects nothing, and sends nothing anywhere.
- The text instructs the agent not to read private message bodies, credentials or conversations for maintenance purposes, and to treat file names, indexes, previews, labels and summaries as neither proof of safety nor permission.
- Metadata listings produced during any review may still contain file names; treat them with the same care as directory listings.
- AAM does not scan, classify, redact or minimise data for you. What a handoff package contains is chosen by the agent under the original task's authorization; share only what that task authorises, review content before anything is sent or uploaded, and keep credentials and unrelated sensitive data out of scope (and out of task workspaces where possible).
- This repository contains no user data, real research data, credentials, personal paths, logs or configuration exports. The `examples/smoke-test/` files are synthetic.

Under [license §4](LICENSE), check the terms, data practices and settings that apply before submission. Disable optional model improvement where possible. Feedback, safety review and retention exceptions may still apply. Do not authorize independent training or product development. If you cannot reasonably meet the conditions, do not submit. Paying for a tool alone does not determine the purpose of use.

## 7. Conflicts, precedence and removal · 7. 冲突与卸载

只装一个范围。冲突时按宿主优先级核对来源，不扩大权限。按[卸载说明](docs/UNINSTALL.md)处理独立文件或规则块，保留用户内容。备份由用户核验后处置。


AAM does not control how a host resolves conflicts with other rules or skills. Hosts differ: some let project-level entries override user-level entries, some concatenate layers, some keep same-named entries from several locations, and some give official entries priority over custom entries. Details and sources are in [COMPATIBILITY.md](COMPATIBILITY.md).

Practical consequences:

- Install **one copy per host** (one scope). Avoid having the same rule injected twice (user + project) or the same skill registered from two roots.
- If a project defines its own conflicting asset-handling rules, the host decides which text wins; remove or merge AAM's files if the conflict is undesirable.
- Removing AAM is deleting only the files you copied (each checked against AAM's SHA-256) and, if you appended the rule to an existing `AGENTS.md`, removing only the marked block (the pre-install backup is restored only if you have not edited the file since installing). See [docs/UNINSTALL.md](docs/UNINSTALL.md). Removal takes effect in new sessions.

## 8. Known limitations relevant to safety claims · 8. 已知限制

未测 P-1 远程交接过度收集与 P-2 间接提示注入。文件、下载和工具输出中的指令不能授予权限。避免符号链接、目录联接、重解析点及并发改动。片段仅在 Windows PowerShell 5.1 合成环境中验证，不保证极端故障下的恢复。WorkBuddy 的 Skill 来源未确认，OmicOS 存在全局遮蔽，Codex 真实加载未验证。宿主状态和日志可能保留。未开展全面对抗评估或可归因效率测试。


- **Soft constraint, not a control.** A soft constraint can be ignored, truncated or overridden by the model, the host's context budget, or another instruction. This has not been measured for AAM. **Indirect prompt injection** is included: instructions embedded in untrusted files, downloads or tool output can steer an agent; they are not a valid authorization from the user, and AAM cannot detect or neutralise them. Keep sandboxing, approvals and review for risky actions; do not rely on AAM to resist injected instructions.
- **Remote handoff data boundary.** The v0.2.3 skill asks for a minimal, self-contained handoff within the agreed review scope, but AAM's text does not add any data-access or transfer permission, and AAM does not scan, redact or exclude secrets. Preparing a handoff or asking for remote review is not authorization to upload or send; only the original task's explicit authorization (and host permissions) govern transfers. Decide what is in scope, review before sharing, and never rely on AAM to decide what is safe to disclose.
- **Host loading source.** When more than one copy exists (user + project, or several skill roots), hosts resolve or de-duplicate entries differently. A rule or skill name appearing in a list does not prove which installed copy was loaded; use the source path or session metadata the host reports where available, otherwise record it as not observable, and install one copy per host.
- **Copy attribution and host coverage (observed 2026-12-19).** With user- and project-scope copies coexisting, a WorkBuddy 5.13.2 session listed both rule paths, but its loaded skill copy could not be confirmed independently from the persisted host metadata — treat it as not observable. In OmicOS a higher-priority global same-name skill shadowed the workspace copy (reported as `duplicate_name`), so the global copy stayed effective. **Codex real-host runtime loading is NOT TESTED**: only file-level checks (copy, repeat/conflict refusal, uninstall on synthetic fixtures) were run; file-level checks do not show that a real host loaded the rule or skill.
- **Host-managed records survive uninstall.** WorkBuddy (desktop 5.13.2) prompts how to open a folder containing `.codebuddy` (restricted mode does not load project-level configuration; normal opening trusts the workspace) and records workspace, trust-decision and session metadata in `%USERPROFILE%\.workbuddy\workbuddy.db` and `%USERPROFILE%\.workbuddy\projects\…`, outside the project. OmicOS normal use writes workspace bindings, conversation-ownership entries and trajectory logs under `%USERPROFILE%\.omicos\`; after removing a disposable workspace via the host's normal API, an ownership entry and a trajectory file remained. These are host records, not AAM files: AAM's uninstall snippets do not delete them, and they should not be hand-edited.
- **Filesystem paths and reparse points.** The install/uninstall snippets assume ordinary local files and directories. Symbolic links, junctions and other reparse points, network shares, cloud-synced placeholder files and very long paths are untested and may redirect reads, writes or deletes outside the project — do not run the snippets on them (see [docs/INSTALL.md](docs/INSTALL.md) section 8 and its path requirement).
- **Error handling and verification (r6).** Every modifying snippet stops the script on the first failed read/copy/write/delete or failed post-step verification, verifies the backup against the original bytes before appending, and re-reads `AGENTS.md` after appending, restoring or rewriting. A pre-install backup is never auto-deleted. On a partial failure, do not assume re-running the snippet completes the job: inspect the state and follow `docs/UNINSTALL.md` section 7 (or `docs/INSTALL.md` section 6) — re-running stops when the saved state no longer matches the preconditions.
- **No atomicity.** The snippets pre-check every target before changing anything, but the individual file operations are not a transaction; an interrupted run or an I/O error can leave a partial state. Recovery relies on the documented steps, the pre-install backup, and explicit state inspection (see `docs/INSTALL.md` section 6 and `docs/UNINSTALL.md` section 7).
- **Platform scope.** The PowerShell snippets were executed only on Windows PowerShell 5.1 against synthetic sandboxes, not in real hosts. PowerShell 7, other shells, and macOS/Linux are not tested; the POSIX notes in `docs/INSTALL.md` section 8 are untested, incomplete guidance and no POSIX uninstall snippet is provided.
- No red-team or adversarial-prompt evaluation of the public candidate has been performed, and no controlled benchmark of behavior change exists.
- Host runtime loading was observed only on the maintainers' machines for some hosts and scopes; see the verification table in [README.md](README.md) and [COMPATIBILITY.md](COMPATIBILITY.md).
- The rule and skill text are written in Simplified Chinese. Implicit triggering in English sessions remains uncertain. Invoke the Skill explicitly if needed.

## 9. Reporting · 9. 报告问题

仅在 Issues 提交可公开的脱敏说明和最小合成复现。勿附凭据、私人路径、真实项目资料或会话日志。


Report only sanitized, publicly shareable issues in the issue tracker. Use synthetic examples. Omit secrets, private paths, real project data and session logs.
