# Compatibility · 兼容性与证据范围

## Candidate observations

**后续候选观察 · AAM-018 / 019**　下表记录同一小型合成任务，含 WorkBuddy 补测。候选加了来源标记，技能使用独立名称。三份终稿均修正了错误结论和引用，保留同文不同职责的材料。没有干净对照，不能量化收益。

The marked candidate used a distinct skill name. All three saved summaries corrected the sample comparison and references while retaining separate evidence roles. This small exercise had no clean control group.

| Host | Observed path · 实际路径 | Limit · 限制 |
|---|---|---|
| Codex | A project marker reached the model. The CLI saved the final answer from supplied inputs. 项目标记生效，外层提供输入并通过 CLI 保存答复。 | Native file tools failed. No verified start or stop receipt. 文件工具失败，未确认原生事件。 |
| WorkBuddy | The follow-up read both files explicitly, updated the draft and read it back. 补测显式读取规则和技能，写入后回读。 | The workspace differed from the fixture. Skill selection failed twice. 工作目录不同，两次技能调用失败。 |
| OmicOS | Session records showed both rules, an explicit skill call, a write and a readback. 两层规则并存，显式技能调用及写后回读有记录。 | The integrity check passed in warning mode. The reviewer timed out. 完整性检查通过，审阅超时。 |

No automatic enforcement was established. External checks, MCP tools, hooks and native plugins are outside the V1 installation. 未验收自动强制执行，V1 不安装外部核验器、MCP、Hook 或原生插件。

## Release evidence · 发布时证据

本文为发布时的历史记录。DOC 表示宿主文档，STATIC 表示文件或设置检查，SYNTH 表示合成场景，HOST-EVID 表示单机真实会话观察。文件安装、宿主发现、会话实际加载和模型遵从是不同问题。

历史 F4 文件级验证在 Windows PowerShell 5.1 合成目录中通过 11/11，使用较早片段。r7 的 118/118 是隔离合成断言，未重做三宿主集成。WorkBuddy 和 OmicOS 各有一次限定发现会话。真实跨平台行为、自动触发和效率收益均未充分验证。


What each host loads, from where, in what order, and how confident we are.

Legend for **evidence**:

- **DOC** — stated in official host documentation (accessed 2026-12-16/17 unless noted).
- **STATIC** — verified by reading host application code or on-disk files; no live behavior test.
- **SYNTH** — our copy/append/uninstall procedures exercised in an isolated sandbox emulating the host layout (validates the procedure, not the host).
- **HOST-EVID** — observed on the maintainers' machine in a real host session before this release (single-machine evidence, reused from internal records).
- **NOT TESTED** — no evidence.

**Scope of these evidence labels.** Unless stated otherwise, they are Windows single-machine observations or synthetic work: the documented PowerShell snippets were executed only on Windows PowerShell 5.1 against synthetic sandboxes (not real host installs); the POSIX notes in `docs/INSTALL.md` section 8 are untested and incomplete (no POSIX uninstall snippet); PowerShell 7, macOS/Linux, symbolic links/junctions/reparse points and remote-handoff/prompt-injection behaviour are NOT TESTED. Runtime loading evidence is single-machine and pre-release. When several copies of a rule or skill exist, a name appearing in a list or session does not prove which copy was loaded — check the source path or session metadata the host reports, or record it as not observable. Latest single-machine validation (2026-12-19, Windows): file-level install / repeat-install / same-name conflict / uninstall checks passed for WorkBuddy (4/4) and OmicOS (2/2), and file-level Codex checks passed (5/5) against synthetic fixtures with Windows PowerShell 5.1; WorkBuddy and OmicOS each had one read-only discovery session with the limits noted below; real Codex runtime loading is **NOT TESTED**. The r6 error-handling/verification changes to the snippets were tested only in isolated synthetic folders on Windows PowerShell 5.1 (including injected backup-copy, restore/rewrite-write and partial-uninstall failures) plus a local Git line-ending check; they were not re-run in real hosts. File installation, host discovery and actual loading of a specified copy are distinct outcomes — see the README verification status.

AAM's frozen text is written in **Simplified Chinese**. Its frontmatter `name` is `agent-asset-manager` (lowercase, hyphens, matches directory name, 20 characters) and `description` is one Chinese sentence — valid on every host below. English overview: see [README.md](README.md).

---

## 0. Google Antigravity (desktop) · 0. Antigravity 桌面版（v1.1.0 新增实测）

推荐使用仓库内置的纯文本原生插件整包 `antigravity-plugin/`（项目级复制为 `<project>/.agents/plugins/agent-asset-manager/`，或全局级复制为 `~/.gemini/config/plugins/agent-asset-manager/`），通过单一开关同步启停 `rules/AGENTS.md`（无 YAML 前言原文，上限 24,000 B）与 `skills/agent-asset-manager/SKILL.md`。不含 MCP、Sidecar 或 Hook（Antigravity 用户/工作区级 `hooks.json` 为 `fail-open`，本版明确不启用全局 Hook）。

| | Project scope (recommended) | User / global scope (optional) |
|---|---|---|
| Plugin bundle | `<project>/.agents/plugins/agent-asset-manager/` | `~/.gemini/config/plugins/agent-asset-manager/` |
| Standalone alternative | `<project>/AGENTS.md` + `<project>/.agents/skills/agent-asset-manager/SKILL.md` | `~/.gemini/AGENTS.md` + `~/.agents/skills/agent-asset-manager/SKILL.md` |
| Evidence | Live `GetAllPlugins` native discovery verified (`disabled: false`, `isGlobal: false`, `rules` + `skills` parsed); 25 isolated blind runs on Windows covering Q&A, 1-line fix, cache reuse/recompute, authorized `.tmp`, complex delivery & cross-AI handoff. Interactive UI toggle requires user action in Customizations UI (`customization://agent-asset-manager`). | Cross-host note: Antigravity unconditionally scans `~/.agents/skills/` from the user's environment (`skills.json` `exclude` does not filter environment-inherited skills). If Codex shares the same OS user, keep `~/.agents/skills/agent-asset-manager/SKILL.md` synchronized to the same version (check with `python -I -B tools/verify_delivery.py --check-install`). |

---

## 1. WorkBuddy (desktop) · 1. WorkBuddy 桌面版

项目规则位于 `.codebuddy/rules`，项目技能位于 `.workbuddy/skills`。用户级规则与技能位于 `~/.workbuddy` 下相应目录。历史文件检查 4/4。Windows 桌面 5.13.2 打开项目可能提示信任，受限模式会限制项目配置。一次会话中用户级和项目级规则均出现，无法从宿主证据独立确认所用 Skill 副本。信任记录、工作区与会话元数据可能保留。只装一个范围，改变后新建会话。


| | Project scope (recommended) | User scope (optional) |
|---|---|---|
| Rule | `<project>/.codebuddy/rules/agent-asset-rules.md` | `~/.workbuddy/rules/agent-asset-rules.md` |
| Skill | `<project>/.workbuddy/skills/agent-asset-manager/SKILL.md` | `~/.workbuddy/skills/agent-asset-manager/SKILL.md` |
| Applies to | Sessions whose working directory is that project | All projects on this machine |
| Evidence | Paths & loading: DOC + STATIC; file-level install/repeat/conflict/uninstall: PASS (single-machine, synthetic project, 2026-12-19); rule injection: observed in one session (both user- and project-scope rules listed); loaded skill copy: NOT OBSERVABLE | DOC + STATIC; SYNTH; HOST-EVID (rule text injected and skill listed in a session) |

Loading and behavior (as documented / statically checked):

- Rules under `.codebuddy/rules/` are scanned as `.md` files; a plain Markdown file **without frontmatter** (as AAM's rule is) is treated as an always-on rule and injected at the start of a conversation. There is a size cap per rule file (40,000 bytes reported in the earlier static check); AAM's rule is 3,380 bytes.
- Rules are read at the start of a **new** conversation; edits are not hot-reloaded into an open conversation.
- Project skills are visible only in that project; user-scope skills (uploaded/created skills) are usable by all projects (official Skills doc).
- The official WorkBuddy Skills page also notes that imported skill packages pass a host security check; AAM is plain text with no scripts.

Precedence and conflicts:

- WorkBuddy documentation for project-level code configuration states rules/skills/agents follow **project level > user level**, with project-level winning on the same name, and that projects are isolated from one another.
- Different WorkBuddy editions differ in paths: the official project page also lists `.codebuddy/skills/` for code-development scenarios, while the desktop application's static check and daily use on the maintainers' machine used `.workbuddy/skills/`. If a skill does not appear in your edition, check your WorkBuddy version's docs/settings; **do not install into both locations at once**.
- **Workspace trust prompt and host-managed writes** (Windows desktop 5.13.2, observed 2026-12-19): opening a project folder containing `.codebuddy` showed a prompt offering restricted mode (project-level configuration is not loaded; terminal commands are not run automatically) or normal opening; normal opening asked to trust the workspace. WorkBuddy then wrote workspace, trust-decision and session records to `%USERPROFILE%\.workbuddy\` (`workbuddy.db` and `projects\<encoded-path>\`), outside the project directory. These are host-managed records and are not removed by AAM's uninstall snippets.
- **Skill source with coexisting copies** (observed 2026-12-19): a session reply reported the project-scope skill directory, and the persisted rule context listed both the user-scope and project-scope rule paths (both the frozen text), but the persisted session did not include the host skill-list metadata and the local skill index in `workbuddy.db` listed only the user-scope copy. Which skill copy was loaded is therefore **NOT OBSERVABLE** — do not infer it from a name appearing in a reply; keep one copy per host.

- **v1.1.0 cross-host trial (WorkBuddy desktop 5.13.2, 2026-12-23)**: In an isolated project with `.codebuddy/rules/agent-asset-rules.md` (`v1.1.0` candidate) and `.workbuddy/skills/` while user-scope `v1.0.0` remained installed under `~/.workbuddy`, WorkBuddy loaded the project rule and overrode user-scope `v1.0.0` (converging a 3-file remote handoff into 1 self-contained document with 0 temp/`__pycache__` residue). However, WorkBuddy 5.13.2's built-in `Skill` tool again did **not** discover the project skill under `.workbuddy/skills/` (the model read `SKILL.md` directly instead), matching the earlier `AAM-018/019` observation. Verify `.codebuddy/skills/` or user-scope `~/.workbuddy/skills/` for your WorkBuddy edition, and keep one copy per host.

## 2. Codex (CLI / desktop) · 2. Codex

项目规则用 `AGENTS.md`，技能用 `.agents/skills`。用户级规则位于 Codex 主目录，用户技能通常位于 `~/.agents/skills`。同级优先检查 `AGENTS.override.md`，还可能使用配置的候选文件。项目指令从根向当前目录合并，较深层指令可覆盖上层，注意累计字节预算。用技能选择器或显式名称核对。历史文件检查 5/5。真实目标项目加载 D-CX 未测试。


| | Project scope (recommended) | User scope (optional) |
|---|---|---|
| Rule | `<project>/AGENTS.md` (create if absent; otherwise append a marked block — never overwrite) | `~/.codex/AGENTS.md` |
| Skill | `<project>/.agents/skills/agent-asset-manager/SKILL.md` | `~/.agents/skills/agent-asset-manager/SKILL.md` |
| Evidence | Paths & precedence: DOC; file-level install/repeat/conflict/uninstall: PASS (single-machine, synthetic fixtures, 2026-12-19); runtime loading: **NOT TESTED** | Paths: DOC; files installed on maintainers' machine: STATIC; runtime loading: **NOT TESTED** |

Rule loading (official AGENTS.md guide, verified 2026-12-16; the docs site returned HTTP 403 on 2026-12-17 so it was not re-fetched):

- **Global scope**: in the Codex home (`~/.codex` unless `CODEX_HOME` is set), Codex reads `AGENTS.override.md` if it exists, otherwise `AGENTS.md`. Only the first non-empty file at this level is used. **If you already have `~/.codex/AGENTS.override.md`, a rule placed in `~/.codex/AGENTS.md` will not be read** — put it in the override file instead, or use project scope.
- **Project scope**: starting at the project root (normally the Git root), Codex checks each directory down to the current working directory for `AGENTS.override.md`, then `AGENTS.md`, then any configured `project_doc_fallback_filenames`, taking at most one file per directory.
- **Merge order**: files are concatenated root-down; deeper (closer to the working directory) guidance appears later and overrides earlier guidance on conflict.
- **Size limit**: `project_doc_max_bytes` defaults to 32 KiB; empty files are skipped. AAM's 3,380-byte rule fits comfortably, but check your remaining budget if your AGENTS.md chain is already large.

Skill loading (official skills documentation, verified 2026-12-16; secondary summaries 2026-12-17):

- Discovery: repository `.agents/skills/` from the working directory up to the repository root; user `~/.agents/skills/`; admin `/etc/codex/skills`; plus system/built-in skills.
- Format: a directory containing `SKILL.md` with YAML frontmatter `name` and `description`; extra files (scripts, references, `agents/openai.yaml`) are optional and absent here.
- Invocation: explicitly by mentioning the skill (e.g. `$agent-asset-manager` in the prompt or picking it from the skill selector), or implicitly when the task matches the `description`. Progressive disclosure: metadata is cheap; the body loads when selected.
- Disabling without deleting: `[[skills.config]]` entries in `~/.codex/config.toml` (optional; AAM does not edit this file).
- Conflicts: when copies of the same skill name exist in several discovery locations, hosts/versions differ in whether both are listed or one shadows another — **install in exactly one scope** and remove duplicates if you see the same skill twice.
- **Real-host runtime loading: NOT TESTED.** The 2026-12-19 Codex pass was file-level only (synthetic fixtures, Windows PowerShell 5.1): no real Codex project session was started and a verified project-bound entry for the test folder was not confirmed (the available thread stayed bound to another project). Do not describe Codex as real-host validated or as having loaded AAM in a Codex session; verify it in your own new Codex session.

## 3. OmicOS · 3. OmicOS

工作区推荐 `skills/agent-asset-manager/SKILL.md`，不要并存同名目录包和单文件技能。检查登录、订阅、执行端和支持重新扫描的 Core/UI，远程执行时文件要位于实际执行端。重新扫描后在新会话显式调用并查工具记录。工作区技能流程没有确定的工作区规则路径。Core 0.5.25 起可选用户级规则。历史文件检查 2/2。曾观察到用户级规则生效、全局同名 Skill 遮蔽工作区副本，且会话上下文没有技能列表。卸载后绑定和日志可能保留。


| | Workspace scope (recommended) | User scope (optional, advanced) |
|---|---|---|
| Rule | No documented workspace rule file for the custom-skill flow — see note | `~/.omicos/AGENTS.md` (OmicOS core ≥ 0.5.25) |
| Skill | `<workspace>/skills/agent-asset-manager/SKILL.md` (legacy `.omicos/skills/` still accepted) | Dedicated skill root exposed via `OMICOS_SKILL_ROOTS` |
| Evidence | DOC (custom-skill page, accessed 2026-12-17); file-level install/repeat/conflict/uninstall: PASS (single-machine, synthetic workspace, 2026-12-19); one read-only session: scoped (see below) | Prior-round evidence only: HOST-EVID on Windows core 0.5.28; not re-verified in this release round |

Loading and behavior (official "custom skills in the current workspace" page):

- Put the skill at `skills/<name>/SKILL.md` (directory package) or `skills/<name>.md` (single file; no bundled resources). Keep only one of the two.
- After adding files, open the host's Skills page for that workspace and click **Rescan workspace** (requires a Core/UI version with workspace rescan; cloud-process-only sessions cannot scan remote-end skills). The workspace path and run location shown in the panel must match where you put the files (for SSH, save on the remote machine).
- Use it explicitly: select the skill and choose "use in a new conversation", or ask the agent to invoke it. Verify in the tool steps that the `skill` tool was called with `name` = `agent-asset-manager`; listing in the panel only proves discovery, not that a given conversation loaded the body.
- Requirements: a paid entitlement (Plus/Pro/Lab/Enterprise) and a logged-in run endpoint with valid subscription credentials.
- Conflicts: within the same root, a directory package takes precedence over a single file; a custom entry with the same name as an official entry yields to the official one (rename and rescan). Use the unique name `agent-asset-manager`.
- User-level rule: OmicOS core 0.5.25 (2026-11-23) added user-level `~/.omicos/AGENTS.md`; in the maintainers' environment (core 0.5.28, Windows) the host metadata confirmed this path as the effective global rule file and a real session showed the rule injected once. Workspace-level `AGENTS.md` is **not** documented on the custom-skill page; do not assume it works.
- Advanced global skill: `OMICOS_SKILL_ROOTS` (equivalently `--skill-root`) names the highest-priority local skill root; a dedicated root containing only `agent-asset-manager/SKILL.md` works. The variable is read when the desktop/core process starts, so a full restart is required, and a non-empty prior value must not be overwritten. This is a user configuration change and is **not** required for workspace scope.
- **Same-name global skill shadows the workspace copy** (observed 2026-12-19): with AAM's `skills\agent-asset-manager\SKILL.md` present in a workspace, the host's `/api/skills` rescan reported the workspace copy with diagnostic `duplicate_name` ("Skill name 'agent-asset-manager' is already supplied by a higher-priority candidate") and the effective `source_path` remained the existing global skill in a root exposed through `OMICOS_SKILL_ROOTS`, so the workspace copy was shadowed (ineffective). After removing the workspace `SKILL.md`, rescan reported `missing_skill_md` for the folder containing only the user's own file, while the effective source remained the global copy. Check the reported source path and keep one copy per host.
- **Host-managed metadata and trajectory logs** (observed 2026-12-19): normal OmicOS use wrote host state outside the workspace under `%USERPROFILE%\.omicos\` — `workspace_bindings.json`, `conversations.json`, `conversation_ownership.json`, `conversation_sync.state.json` and a trajectory JSONL under `trajectories\<id>\`. After the disposable test conversation and workspace were removed through the normal API, `conversation_ownership.json` still contained the session entry and the trajectory JSONL remained. These are host records, not AAM files: do not hand-edit them and do not expect AAM's uninstall snippet to remove them.
- **Session content**: in that single read-only session the visible project rule came from the user-level `%USERPROFILE%\.omicos\AGENTS.md` (frozen text hash), and the session context contained no skill list; the host-side `/api/skills` response was the skill-source evidence.

## 4. Other Agent Skills–compatible hosts · 4. 其他宿主

先检查是否支持 Markdown 项目指令、Skill 目录结构、加载优先级及编码。手工适配前备份，隔离验证。尚无其他宿主的兼容性结论。


`SKILL.md` is an open format (Agent Skills standard) adopted by many agents. As an example, Claude Code documents personal `~/.claude/skills/<name>/SKILL.md` and project `.claude/skills/<name>/SKILL.md` (accessed 2026-12-17), with Enterprise > Personal > Project precedence for same-name skills, and uses `CLAUDE.md` rather than `AGENTS.md` for persistent instructions.

AAM has **not** been tested on any host other than those above. If you want to try another host, follow that host's own documentation for where to put rule text and `SKILL.md`, and verify discovery in a new session. Do not assume `AGENTS.md` paths or precedence carry over.

---

## 5. Why the text is not translated · 5. 语言

两份实际生效的 T3 v0.2.3 文本仅有中文版本。双语说明不改变受测字节。英语任务可显式调用并核对结果。


The rule and skill are frozen at v0.2.3 (T3). Translating them would change the byte identity under test and create a second variant to maintain; this release keeps the tested text unchanged and provides bilingual documentation around it.

Practical impact: the skill's implicit-selection signal is its Chinese `description`. Models generally understand it, but an English-only conversation may be less likely to auto-select the skill. **Explicit invocation is the reliable path** (ask for `agent-asset-manager` by name; in Codex use `$agent-asset-manager`). Trigger rates in either language are **NOT TESTED**.

## 6. Requirements at a glance · 6. 运行要求

规则 3,564 字节，Skill 5,814 字节（合并 9,378 字节，较 v1.0.0 精简 12.8%）。AAM 核心自身不需要运行时、依赖、联网或后台任务；可选只读脚本 `tools/verify_delivery.py` 仅使用 Python 3.10+ 标准库，按需手工运行、不自动安装。保留 Git 换行属性，编辑器仍可能改变字节。卸载先检查身份，回读验证，保留备份，出错停止。


| Requirement | AAM (`v1.1.0`) |
|---|---|
| Runtime / language / packages | Core: None (plain Markdown/text). Optional `tools/verify_delivery.py`: Python 3.10+ stdlib only |
| Network at install or use | None from AAM itself |
| Disk footprint (core) | 9,378 bytes of text (2 files: rule 3,564 B + skill 5,814 B) |
| Recurring context cost | Rule 3,564 bytes in every session where it applies; skill body 5,814 bytes only when selected |
| Automation / hooks / services | None installed or registered |
| Platforms tested | Windows PowerShell 5.1 only (synthetic sandboxes; not real hosts). PowerShell 7, other shells and macOS/Linux NOT TESTED |
| Uninstall | Pre-check every target first (rule file, `SKILL.md`, `AGENTS.md` block/prefix — including a case-sensitive check that the block body is still AAM's rule text — and the backup relation); verify and restore the backup only when byte-exact; then delete AAM's files/block only after hash checks, verify each removal, remove the skill folder only if empty; never delete recursively; stop on first failed read/write/delete/verification; backup is always kept for manual review (never auto-deleted); new session required |

**Git byte preservation.** The repository includes `.gitattributes` with `* -text`, so Git performs no line-ending conversion on checkout/commit: the frozen rule/skill files and example files retain their original LF bytes under any `core.autocrlf` setting. This does not replace the SHA-256 checks above — still verify hashes after copying.
