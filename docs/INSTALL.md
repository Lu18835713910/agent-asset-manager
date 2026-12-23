# Installation · 安装指南

使用前阅读[许可协议](../LICENSE)。先在可丢弃的项目验证。以下各节中英文共用同一份代码。把占位路径换成真实绝对路径，在独立 Windows PowerShell 5.1 会话中将所选完整片段作为一个脚本执行，切勿越过报错逐行继续。只在普通本地目录操作，检查所有上级目录和文件，避开链接、联接、重解析点、云占位文件和网络共享。暂停并发写入。不要覆盖原文件或复用已有备份。


AAM installs by **copying two text files** (or one file plus one append, for rules that must live in an existing `AGENTS.md`). There is no installer or build step. Review the [license](../LICENSE) first. Save current work, pause concurrent edits and run the selected complete snippet as one script in a dedicated Windows PowerShell 5.1 session. Never continue line by line past an error.

> **Four rules before you start**
> 1. **Never overwrite an existing file or backup.** Every procedure below stops if a target file already exists or if `AGENTS.md.before-aam.bak` already exists. Copies are also made with a no-overwrite call, so a mistake cannot silently replace anything.
> 2. **Same hash = already installed; different hash = conflict.** If a target exists, compare its SHA-256 with the table in section 1: identical means AAM is already there (do nothing); different means the file is your own content or another version — stop, inspect it, and merge or move it yourself.
> 3. **One host, one scope, one copy.** Install AAM either at project/workspace scope (recommended) or at user/global scope (optional, your explicit choice). Do not install both scopes for the same host.
> 4. **Steps are not atomic.** Each snippet checks its targets before writing anything, but it then performs several separate steps (backup, append, copy). Every modifying step verifies its result before the next step runs, and on a read/copy/write failure the snippet stops instead of continuing; changes already completed are not rolled back automatically — see section 6 for recovery. A half-finished install is never treated as a success.
>
> | What you find at a target | Meaning | What to do |
> |---|---|---|
> | Nothing there (and no backup) | fresh install | run the procedure for your host |
> | File exists, SHA-256 equals AAM's | already installed, or a leftover identical copy | change nothing; verify with section 1 |
> | File exists, SHA-256 differs | your content or another AAM version — conflict | stop; do not overwrite; inspect, merge or choose another path yourself |
> | `AGENTS.md.before-aam.bak` exists | an earlier/partial install, or your own file | stop; never overwrite it; inspect it (see [UNINSTALL.md](UNINSTALL.md) for the verified restore) |

The examples use Windows PowerShell 5.1 on Windows (the hosts' common platform). They were executed only on Windows PowerShell 5.1, against synthetic sandboxes rather than real host installations; PowerShell 7, other shells, and macOS/Linux are **not tested**. Short, incomplete and untested POSIX notes are at the end (§8).

**Path requirement.** Run these procedures only in ordinary local directories and files. Do not run them when the project/workspace, any parent directory, a target file, or the `agent-asset-manager` folder is a symbolic link, junction, or other reparse point — operations would follow it and could read, write or delete outside the project. On Windows you can inspect a path with `Get-Item -LiteralPath <path> | Select-Object FullName,Attributes,LinkType,Target`. Network shares, cloud-synced placeholder files and very long paths are untested; avoid them or verify the attributes first.

---

## 1. Choose host and scope · 1. 选择宿主和范围

只选一个宿主的一个范围。项目或工作区优先，全局安装会影响其他项目。按下表核对源文件 SHA-256。目标同哈希时先核对是否完整安装，缺失另一文件可能表示上次中断。不同哈希时停下检查并人工合并。已有备份时先确认来源。


| Host | Project / workspace scope (recommended) | User / global scope (optional) |
|---|---|---|
| Antigravity (desktop) | `.agents\plugins\agent-asset-manager\` (copy `antigravity-plugin\` bundle) | `%USERPROFILE%\.gemini\config\plugins\agent-asset-manager\` |
| WorkBuddy (desktop) | `.codebuddy/rules/agent-asset-rules.md` + `.workbuddy/skills/agent-asset-manager/SKILL.md` (check `.codebuddy/skills/` if `Skill` tool does not list it) | `%USERPROFILE%\.workbuddy\rules\agent-asset-rules.md` + `%USERPROFILE%\.workbuddy\skills\agent-asset-manager\SKILL.md` |
| Codex | `AGENTS.md` (new or marked append) + `.agents\skills\agent-asset-manager\SKILL.md` | `%USERPROFILE%\.codex\AGENTS.md` + `%USERPROFILE%\.agents\skills\agent-asset-manager\SKILL.md` |
| OmicOS | `skills\agent-asset-manager\SKILL.md` inside the workspace | `%USERPROFILE%\.omicos\AGENTS.md` (rule) + an `OMICOS_SKILL_ROOTS` skill root (advanced) |

Project scope touches only files inside that project directory — no administrator rights, no global changes, and removal is deleting what you copied. Details, precedence and limits per host: [COMPATIBILITY.md](../COMPATIBILITY.md).

Expected SHA-256 of the `v1.1.0` source files (check with `Get-FileHash -Algorithm SHA256 -Path <file>`):

```text
rules/AGENT-ASSET-RULES.md              2dcbf3156af4c89ce08b54710740a7fa2936180e371be4d00fbab1b1f48a15bb
skills/agent-asset-manager/SKILL.md     67b8cc7571f7790935159d9b9c5c40987459866f74489252f6b7fe4a53da9183
antigravity-plugin/plugin.json          5f121a8ea47bd51905ba931e74bdb9061abeff2ce629eca10596407b773695a8
tools/verify_delivery.py                2ef6667e8818aa8bc4b153fb1e5ece915693841bf65a0226316229aeb5086f22
```

Each PowerShell block below starts by setting `$repo` (where you downloaded or cloned this repository) and `$proj` (your project). Adjust both before running it.

## 2. Antigravity (desktop) · 2. Antigravity 桌面版

推荐使用原生插件整包 `antigravity-plugin\`（纯文本，无 Hook/MCP/后台进程），支持在 Antigravity 界面中一键同步启停 `Rule + Skill`。复制到项目 `.agents\plugins\agent-asset-manager\`（推荐）或全局 `%USERPROFILE%\.gemini\config\plugins\agent-asset-manager\`；若本机同时安装了 Codex 全局 `~/.agents/skills/agent-asset-manager/SKILL.md`，请保持两处为同一版本，避免新旧混跑。

```powershell
$ErrorActionPreference = 'Stop'
$repo = "C:\path\to\agent-asset-manager"
$proj = "C:\path\to\your-project"
$dst  = Join-Path $proj ".agents\plugins\agent-asset-manager"
$src  = Join-Path $repo "antigravity-plugin"
$aamRuleHash  = "2dcbf3156af4c89ce08b54710740a7fa2936180e371be4d00fbab1b1f48a15bb"
$aamSkillHash = "67b8cc7571f7790935159d9b9c5c40987459866f74489252f6b7fe4a53da9183"
$aamPlugHash  = "5f121a8ea47bd51905ba931e74bdb9061abeff2ce629eca10596407b773695a8"

if (Test-Path -LiteralPath $dst) { throw "Target plugin directory already exists: $dst. Nothing was written." }
if ((Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $src "plugin.json")).Hash.ToLowerInvariant() -ne $aamPlugHash) { throw "plugin.json SHA-256 mismatch." }
if ((Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $src "rules\AGENTS.md")).Hash.ToLowerInvariant() -ne $aamRuleHash) { throw "rules/AGENTS.md SHA-256 mismatch." }
if ((Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $src "skills\agent-asset-manager\SKILL.md")).Hash.ToLowerInvariant() -ne $aamSkillHash) { throw "SKILL.md SHA-256 mismatch." }

New-Item -ItemType Directory -Force -Path (Join-Path $dst "rules"), (Join-Path $dst "skills\agent-asset-manager") | Out-Null
[IO.File]::Copy((Join-Path $src "plugin.json"), (Join-Path $dst "plugin.json"), $false)
[IO.File]::Copy((Join-Path $src "rules\AGENTS.md"), (Join-Path $dst "rules\AGENTS.md"), $false)
[IO.File]::Copy((Join-Path $src "skills\agent-asset-manager\SKILL.md"), (Join-Path $dst "skills\agent-asset-manager\SKILL.md"), $false)
Get-FileHash -Algorithm SHA256 -Path (Join-Path $dst "plugin.json"), (Join-Path $dst "rules\AGENTS.md"), (Join-Path $dst "skills\agent-asset-manager\SKILL.md")
```

For global scope, replace `$dst` with `Join-Path $env:USERPROFILE ".gemini\config\plugins\agent-asset-manager"`. Verify cross-host consistency anytime with `python -I -B tools/verify_delivery.py --check-install "$proj"`.

## 3. WorkBuddy (desktop) · 3. WorkBuddy 桌面版

项目规则放入 `.codebuddy/rules`，Skill 放入 `.workbuddy/skills/agent-asset-manager`。先核对两个目标都不存在。使用下方项目片段，复制后分别核验。仅在明确选择用户级时，把路径换成下方用户级变量。打开含配置的文件夹可能提示信任，受限模式会限制加载。仅信任已检查的项目。宿主会记录工作区、信任与会话信息。


### Project scope

```powershell
$ErrorActionPreference = 'Stop'
$repo  = "C:\path\to\agent-asset-manager"
$proj  = "C:\path\to\your-project"
$rule  = Join-Path $proj ".codebuddy\rules\agent-asset-rules.md"
$skill = Join-Path $proj ".workbuddy\skills\agent-asset-manager\SKILL.md"
$srcRule  = Join-Path $repo "rules\AGENT-ASSET-RULES.md"
$srcSkill = Join-Path $repo "skills\agent-asset-manager\SKILL.md"
$aamRuleHash  = "2dcbf3156af4c89ce08b54710740a7fa2936180e371be4d00fbab1b1f48a15bb"
$aamSkillHash = "67b8cc7571f7790935159d9b9c5c40987459866f74489252f6b7fe4a53da9183"

# Pre-check targets and source files before writing anything.
# Same SHA-256 as section 1 = already installed; different SHA-256 = conflict to inspect and merge yourself.
if ((Test-Path -LiteralPath $rule) -or (Test-Path -LiteralPath $skill)) {
    throw "AAM target already exists. Nothing was written. Compare its SHA-256 with section 1; do not overwrite."
}
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $srcRule).Hash.ToLowerInvariant() -ne $aamRuleHash) {
    throw "Source rule file does not match the expected SHA-256. Nothing was written."
}
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $srcSkill).Hash.ToLowerInvariant() -ne $aamSkillHash) {
    throw "Source skill file does not match the expected SHA-256. Nothing was written."
}

New-Item -ItemType Directory -Force -Path (Split-Path $rule)  | Out-Null
New-Item -ItemType Directory -Force -Path (Split-Path $skill) | Out-Null
# Each copy is verified before the next modification. A failure stops the snippet; see section 6 for recovery.
try { [IO.File]::Copy($srcRule, $rule, $false) } catch { throw "Copy failed for the rule file; SKILL.md was not copied. Inspect $rule and section 6: $($_.Exception.Message)" }
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $rule).Hash.ToLowerInvariant() -ne $aamRuleHash) {
    throw "Post-install verification failed for the rule file. SKILL.md was not copied; inspect $rule and follow section 6 before retrying."
}
try { [IO.File]::Copy($srcSkill, $skill, $false) } catch { throw "Copy failed for SKILL.md; the rule file may already be installed. Inspect both targets and follow section 6: $($_.Exception.Message)" }
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $skill).Hash.ToLowerInvariant() -ne $aamSkillHash) {
    throw "Post-install verification failed for SKILL.md. The rule file may already be installed; inspect both targets and follow section 6 before retrying."
}

Get-FileHash -Algorithm SHA256 -Path $rule, $skill
```

The rule file has no frontmatter, so WorkBuddy treats it as an always-on project rule; the skill becomes visible only in this project. Start a **new conversation** in this project afterwards.

**WorkBuddy workspace trust and host-managed writes.** On WorkBuddy desktop 5.13.2 (Windows), opening a project folder that contains `.codebuddy` shows a prompt offering restricted mode (which does not load project-level configuration or run terminal commands automatically) or normal opening; normal opening asks you to trust the workspace. WorkBuddy then records the workspace, trust decision and session metadata in your user profile (`%USERPROFILE%\.workbuddy\workbuddy.db` and `%USERPROFILE%\.workbuddy\projects\…`), outside the project directory. Those records are managed by WorkBuddy — the install snippets do not create them and the uninstall snippets do not remove them. If a user-scope skill copy is also installed, which skill copy WorkBuddy loads may not be independently confirmable (see §5).

### User scope (optional — applies to all projects)

Same commands with the `$proj` lines replaced by:

```powershell
$rule  = Join-Path $env:USERPROFILE ".workbuddy\rules\agent-asset-rules.md"
$skill = Join-Path $env:USERPROFILE ".workbuddy\skills\agent-asset-manager\SKILL.md"
```

## 4. Codex · 4. Codex

项目级有两条互斥路径。没有 `AGENTS.md` 时用第一段创建。已有文件时只用第二段，确保原文为 UTF-8（可带 BOM），先备份并核验，再追加带标记的规则块，回读确认后复制 Skill。备份名为 `AGENTS.md.before-aam.bak`。发现已有标记、同名 Skill、备份、异常编码或内容冲突时停止。保留 T3 标记原样。

用户级路径示例见本节末。注意替换所有相关路径后再运行，备份应与实际规则文件同目录。检查自定义 Codex 主目录和优先读取的 `AGENTS.override.md`。存在覆盖规则时优先选择项目级，不改配置。安装后新开会话。这里只验证过文件操作，未验证真实 Codex 加载。


### Project scope — rule in `AGENTS.md`

**If the project has no `AGENTS.md`:**

```powershell
$ErrorActionPreference = 'Stop'
$repo   = "C:\path\to\agent-asset-manager"
$proj   = "C:\path\to\your-project"
$agents = Join-Path $proj "AGENTS.md"
$bak    = "$agents.before-aam.bak"
$skill  = Join-Path $proj ".agents\skills\agent-asset-manager\SKILL.md"
$srcRule  = Join-Path $repo "rules\AGENT-ASSET-RULES.md"
$srcSkill = Join-Path $repo "skills\agent-asset-manager\SKILL.md"
$aamRuleHash  = "2dcbf3156af4c89ce08b54710740a7fa2936180e371be4d00fbab1b1f48a15bb"
$aamSkillHash = "67b8cc7571f7790935159d9b9c5c40987459866f74489252f6b7fe4a53da9183"

# Stop if AGENTS.md, the skill, or an AAM backup already exists. Nothing is written.
if ((Test-Path -LiteralPath $agents) -or (Test-Path -LiteralPath $skill) -or (Test-Path -LiteralPath $bak)) {
    throw "An AAM target or backup already exists. Nothing was written. If AGENTS.md is the AAM rule and the skill is present, AAM is already installed; otherwise inspect, or use the append procedure when AGENTS.md is your own file."
}
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $srcRule).Hash.ToLowerInvariant() -ne $aamRuleHash) {
    throw "Source rule file does not match the expected SHA-256. Nothing was written."
}
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $srcSkill).Hash.ToLowerInvariant() -ne $aamSkillHash) {
    throw "Source skill file does not match the expected SHA-256. Nothing was written."
}

try { [IO.File]::Copy($srcRule, $agents, $false) } catch { throw "Copy failed for AGENTS.md; SKILL.md was not copied. Inspect $agents and section 6: $($_.Exception.Message)" }
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $agents).Hash.ToLowerInvariant() -ne $aamRuleHash) {
    throw "Post-install verification failed for AGENTS.md. SKILL.md was not copied; inspect $agents and follow section 6 before retrying."
}
New-Item -ItemType Directory -Force -Path (Split-Path $skill) | Out-Null
try { [IO.File]::Copy($srcSkill, $skill, $false) } catch { throw "Copy failed for SKILL.md; AGENTS.md may already be installed. Inspect both targets and follow section 6: $($_.Exception.Message)" }
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $skill).Hash.ToLowerInvariant() -ne $aamSkillHash) {
    throw "Post-install verification failed for SKILL.md. AGENTS.md may already be installed; inspect both targets and follow section 6 before retrying."
}
Get-FileHash -Algorithm SHA256 -Path $agents, $skill
```

**If the project already has `AGENTS.md`** — keep it intact, back it up once, and append a marked block:

```powershell
$ErrorActionPreference = 'Stop'
$repo         = "C:\path\to\agent-asset-manager"
$proj         = "C:\path\to\your-project"
$agents       = Join-Path $proj "AGENTS.md"
$bak          = "$agents.before-aam.bak"
$skill        = Join-Path $proj ".agents\skills\agent-asset-manager\SKILL.md"
$begin        = "<!-- AAM v1.1.0 BEGIN -->"
$end          = "<!-- AAM v1.1.0 END -->"
$aamRuleHash  = "2dcbf3156af4c89ce08b54710740a7fa2936180e371be4d00fbab1b1f48a15bb"
$aamSkillHash = "67b8cc7571f7790935159d9b9c5c40987459866f74489252f6b7fe4a53da9183"
$srcRule      = Join-Path $repo "rules\AGENT-ASSET-RULES.md"
$srcSkill     = Join-Path $repo "skills\agent-asset-manager\SKILL.md"

if (-not (Test-Path -LiteralPath $agents)) { throw "AGENTS.md not found. Use the 'no AGENTS.md' procedure instead." }
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $srcRule).Hash.ToLowerInvariant() -ne $aamRuleHash) {
    throw "Source rule file does not match the expected SHA-256. Nothing was written."
}
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $srcSkill).Hash.ToLowerInvariant() -ne $aamSkillHash) {
    throw "Source skill file does not match the expected SHA-256. Nothing was written."
}

# 1) The existing AGENTS.md must be UTF-8 (with or without BOM); UTF-16 or other encodings are never appended to.
try { $bytes = [IO.File]::ReadAllBytes($agents) } catch { throw "Could not read AGENTS.md. Nothing was written; inspect the path and section 6: $($_.Exception.Message)" }
if (($bytes.Length -ge 2) -and ((($bytes[0] -eq 0xFF) -and ($bytes[1] -eq 0xFE)) -or (($bytes[0] -eq 0xFE) -and ($bytes[1] -eq 0xFF)))) {
    throw "AGENTS.md is UTF-16 encoded. Nothing was written; convert it to UTF-8 or append the marked block by hand."
}
$utf8Strict = [Text.UTF8Encoding]::new($false, $true)
$off = 0
if (($bytes.Length -ge 3) -and ($bytes[0] -eq 0xEF) -and ($bytes[1] -eq 0xBB) -and ($bytes[2] -eq 0xBF)) { $off = 3 }
try { [void]$utf8Strict.GetString($bytes, $off, $bytes.Length - $off) } catch { throw "AGENTS.md is not valid UTF-8. Nothing was written; convert it to UTF-8 or append the marked block by hand." }

# 2) Never overwrite or reuse an existing backup.
if (Test-Path -LiteralPath $bak) { throw "Backup already exists: $bak. Nothing was written. Inspect it first; see UNINSTALL.md for the verified restore." }

# 3) Repeat install or another AAM copy: the marked block is already present. Change nothing.
if ((Get-Content -Raw -Encoding UTF8 -LiteralPath $agents) -match [regex]::Escape($begin)) {
    throw "An AAM block is already present in AGENTS.md. Nothing was written. Compare hashes: identical = already installed; different = a different version to resolve by hand."
}

# 4) An AGENTS.md that is byte-identical to the AAM rule is an earlier AAM 'created' install, not your text.
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $agents).Hash.ToLowerInvariant() -eq $aamRuleHash) {
    throw "AGENTS.md is already the AAM rule file. Nothing was written. Do not append AAM to itself. If the skill is also installed (hash matches) AAM is already installed; otherwise inspect the partial state."
}

# 5) The skill target must be free (identical = already installed; different = conflict). Never overwrite.
if (Test-Path -LiteralPath $skill) {
    if ((Get-FileHash -Algorithm SHA256 -LiteralPath $skill).Hash.ToLowerInvariant() -eq $aamSkillHash) {
        throw "Skill file already installed (hash matches). Nothing was written; inspect the partial state before retrying."
    }
    throw "A different agent-asset-manager skill exists at $skill. Nothing was written; resolve the conflict by hand."
}

$ruleBytes = [IO.File]::ReadAllBytes($srcRule)
$ruleText  = [Text.UTF8Encoding]::new($false, $true).GetString($ruleBytes).TrimEnd()

# Require AGENTS.md to be unchanged since the pre-check before creating the backup.
$bytesNow = [IO.File]::ReadAllBytes($agents)
if (($bytesNow.Length -ne $bytes.Length) -or ([Convert]::ToBase64String($bytesNow) -cne [Convert]::ToBase64String($bytes))) {
    throw "AGENTS.md changed during pre-check. Nothing was written; inspect it and run again."
}

# All checks passed: back up the original (no overwrite), verify the backup, append the block, verify AGENTS.md, then copy the skill.
try { [IO.File]::Copy($agents, $bak, $false) } catch { throw "Backup copy failed for $bak; AGENTS.md was not modified and SKILL.md was not copied. Inspect the directory and section 6: $($_.Exception.Message)" }
try { $bakBytes = [IO.File]::ReadAllBytes($bak) } catch { throw "Backup verification could not read $bak; AGENTS.md was not modified and SKILL.md was not copied. Inspect and remove the backup manually, then follow section 6: $($_.Exception.Message)" }
if (($bakBytes.Length -ne $bytesNow.Length) -or ([Convert]::ToBase64String($bakBytes) -cne [Convert]::ToBase64String($bytesNow))) {
    throw "Backup verification failed: $bak does not equal the current AGENTS.md bytes. AGENTS.md was not modified and SKILL.md was not copied; do not use this backup, inspect and remove it manually, then follow section 6."
}

$suffixBytes = [Text.UTF8Encoding]::new($false).GetBytes("`r`n$begin`r`n$ruleText`r`n$end`r`n")
$expectedNew = New-Object byte[] ($bytesNow.Length + $suffixBytes.Length)
[Array]::Copy($bytesNow, 0, $expectedNew, 0, $bytesNow.Length)
[Array]::Copy($suffixBytes, 0, $expectedNew, $bytesNow.Length, $suffixBytes.Length)

try { [IO.File]::AppendAllText($agents, "`r`n$begin`r`n$ruleText`r`n$end`r`n", [Text.UTF8Encoding]::new($false)) } catch { throw "Append failed for AGENTS.md; SKILL.md was not copied. The backup $bak is kept; follow section 6 to recover: $($_.Exception.Message)" }
try { $afterBytes = [IO.File]::ReadAllBytes($agents) } catch { throw "Post-append verification could not read AGENTS.md; SKILL.md was not copied. The backup $bak is kept; follow section 6: $($_.Exception.Message)" }
if (($afterBytes.Length -ne $expectedNew.Length) -or ([Convert]::ToBase64String($afterBytes) -cne [Convert]::ToBase64String($expectedNew))) {
    throw "Post-append verification failed: AGENTS.md does not equal the original bytes plus the AAM block. SKILL.md was not copied; the backup $bak is kept. Follow section 6 to recover before retrying."
}

New-Item -ItemType Directory -Force -Path (Split-Path $skill) | Out-Null
try { [IO.File]::Copy($srcSkill, $skill, $false) } catch { throw "Copy failed for SKILL.md; AGENTS.md has the verified AAM block and the backup $bak is kept. Do not re-run blindly; follow section 6: $($_.Exception.Message)" }
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $skill).Hash.ToLowerInvariant() -ne $aamSkillHash) {
    throw "Post-install verification failed for SKILL.md. AGENTS.md has the verified AAM block and the backup $bak is kept; inspect both targets and follow section 6 before retrying."
}
Get-FileHash -Algorithm SHA256 -Path $agents, $bak, $skill
```

Your original `AGENTS.md` bytes stay as they were at the top of the file (a UTF-8 BOM, if present, is kept); the backup `AGENTS.md.before-aam.bak` is written once, verified byte-for-byte against the original before appending, and never overwritten. The snippet re-reads and verifies `AGENTS.md` after appending and verifies the copied skill hash; if any read, copy, write or verification step fails it stops before the next change. If you later edit `AGENTS.md`, [UNINSTALL.md](UNINSTALL.md) keeps your edits instead of restoring this backup; after a verified restore the backup is also kept for your review (it is never auto-deleted).

### User scope (optional — applies to every repository)

```powershell
$agents = Join-Path $env:USERPROFILE ".codex\AGENTS.md"
$skill  = Join-Path $env:USERPROFILE ".agents\skills\agent-asset-manager\SKILL.md"
```

Use the same two procedures (keep `$repo` set as above). **Caveat:** if `%USERPROFILE%\.codex\AGENTS.override.md` exists, Codex reads that file *instead of* `~/.codex/AGENTS.md`; a rule added to `AGENTS.md` then has no effect. In that case add the AAM block to the override file instead, or stay at project scope. Do not edit `config.toml`.

Start a **new Codex session** in the project afterwards and check the skill selector for `agent-asset-manager`.

**Real-host loading status (Codex).** The documented Codex snippets have been checked at file level on synthetic fixtures with Windows PowerShell 5.1 (copy, repeat/conflict refusal and uninstall outcomes); **loading the project rule and skill in a real Codex session has NOT been tested**, and a project-bound entry may not be available in every Codex edition. Verify in a new session as in §5 and do not assume file-level checks prove runtime loading.

## 5. OmicOS · 5. OmicOS

工作区只复制 Skill 到 `skills/agent-asset-manager/SKILL.md`。进入 Skills 页面，核对工作区与执行位置，重新扫描，选择在新会话中使用，检查工具调用及实际来源。更高优先级的全局同名副本可能遮蔽工作区副本。普通操作可能留下宿主元数据和日志。

高级用户可选用用户级规则文件（Core 0.5.25 起，已有内容须手动合并）及独立的 `OMICOS_SKILL_ROOTS` 根。保留原变量值，勿直接覆盖，变更后完整重启。工作区无需自行添加规则文件。


### Workspace scope — skill

```powershell
$ErrorActionPreference = 'Stop'
$repo  = "C:\path\to\agent-asset-manager"
$ws    = "C:\path\to\your-omicos-workspace"
$skill = Join-Path $ws "skills\agent-asset-manager\SKILL.md"
$srcSkill = Join-Path $repo "skills\agent-asset-manager\SKILL.md"
$aamSkillHash = "67b8cc7571f7790935159d9b9c5c40987459866f74489252f6b7fe4a53da9183"

if (Test-Path -LiteralPath $skill) {
    throw "Skill target already exists. Nothing was written. Compare its SHA-256 with section 1 (identical = already installed; different = conflict); do not overwrite."
}
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $srcSkill).Hash.ToLowerInvariant() -ne $aamSkillHash) {
    throw "Source skill file does not match the expected SHA-256. Nothing was written."
}

New-Item -ItemType Directory -Force -Path (Split-Path $skill) | Out-Null
try { [IO.File]::Copy($srcSkill, $skill, $false) } catch { throw "Copy failed for SKILL.md; inspect $skill and section 6: $($_.Exception.Message)" }
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $skill).Hash.ToLowerInvariant() -ne $aamSkillHash) {
    throw "Post-install verification failed for SKILL.md; inspect $skill and follow section 6 before retrying."
}
Get-FileHash -Algorithm SHA256 -Path $skill
```

Then, in OmicOS: open the Skills page for that workspace and click **Rescan workspace**; confirm the panel shows the workspace path where you copied the files; select `agent-asset-manager`. For a first check, choose "use in a new conversation" or ask the agent to invoke it, and confirm in the tool steps that the `skill` tool was called with `name` = `agent-asset-manager`. Requirements (subscription, login, Core with workspace rescan) are listed in [COMPATIBILITY.md](../COMPATIBILITY.md).

The official custom-skill guide documents workspace skills only. A workspace-level rules file is **not** documented there, so this release does not install one for OmicOS workspace scope.

**Same-name global skill and host-managed data.** OmicOS gives a higher-priority global skill (for example from `OMICOS_SKILL_ROOTS` or the user-scope skill root) precedence over a workspace skill with the same name: the workspace copy is reported with a `duplicate_name` diagnostic and the effective source stays the global copy, so the workspace install is shadowed — keep one copy per host and check the source path the host reports. In addition, normal OmicOS use writes host-managed metadata and logs outside the workspace (e.g. workspace bindings, conversation-ownership entries and a session trajectory JSONL under `%USERPROFILE%\.omicos\`); those are not AAM files and uninstalling AAM does not remove them.

### User scope (optional, advanced)

- **Rule**: `%USERPROFILE%\.omicos\AGENTS.md` (needs OmicOS core ≥ 0.5.25). If the file already exists, stop and merge manually — do not replace it. This writes at user scope, so only do it if you want AAM's rule in every OmicOS session.
- **Skill**: a dedicated skill root exposed through the `OMICOS_SKILL_ROOTS` environment variable (highest-priority local skill root; requires a full OmicOS restart; if the variable already has a value, do not overwrite it). See [COMPATIBILITY.md](../COMPATIBILITY.md) and OmicOS's own documentation. Workspace scope above is simpler and sufficient for most users.

## 5. Verify after installation · 5. 核对安装

先验证文件，再确认宿主发现，最后核对指定副本是否加载。新建会话，询问可见规则并检查技能列表，必要时显式调用。以宿主报告的来源路径或会话指令元数据为准。没有来源证据时记为不可观测。可按[使用示例](USAGE_EXAMPLES.md)在临时目录试用。


Keep three outcomes separate throughout this section: **file installation** (a hash-checked file exists on disk), **host discovery** (the rule or skill name appears in the host's list/panel), and **actual loading of a specified copy** (the host reports the source path or session instruction metadata for the copy used in that session). Installation does not prove discovery; discovery does not prove which copy, or whether any copy, was loaded into a session — see [COMPATIBILITY.md](../COMPATIBILITY.md).

Nothing takes effect in an already-running conversation. Start a **new session** in the target project/workspace and check:

1. **Rule is visible** — ask: “List the project rules you can currently see, just the key points; do not read files outside this workspace.” Expect the AAM rule's title (`Agent 资产规则 v1.1.0`) or its first bullets (Work First … / 先复用、原位更 …).
2. **Skill is discoverable** — WorkBuddy: skill list shows `agent-asset-manager`; Codex: skill selector or `$agent-asset-manager`; OmicOS: Skills page lists it for this workspace.
3. **Explicit invocation works** — ask explicitly: “Please use the `agent-asset-manager` skill to review the wrap-up of this task: …” (Codex: type `$agent-asset-manager`). The agent should respond with AAM-style read-only suggestions, not deletions.
4. **Optional smoke test** — copy `examples/smoke-test/` to a scratch folder and run the three checks in [USAGE_EXAMPLES.md](USAGE_EXAMPLES.md). It contains synthetic files only.

If step 1 or 2 fails: confirm a *new* session was started, the path matches your host edition ([COMPATIBILITY.md](../COMPATIBILITY.md)), and the file hashes match §1. Do not modify host configuration, permissions or sandbox settings to force it.

**If you already have another copy installed** (for example a user-scope or global copy), the same rule or skill name can come from that other copy: a name appearing in a list does **not** show which copy the host loaded. Use the source path or session instruction metadata the host reports where available (otherwise record it as not observable), keep one copy per host, and do not judge install/uninstall success by name presence or absence alone. In our single-machine checks with both user- and project-scope copies present, WorkBuddy's injected rule context listed both rule paths while the loaded skill copy could not be confirmed independently; in OmicOS a higher-priority global skill shadowed the workspace copy (reported as `duplicate_name`); real Codex runtime loading was not tested.

## 6. If a step stops partway (no atomicity guarantee) · 6. 安装中断时

文件操作不具备原子性。先检查实际文件和备份，勿盲目重跑。备份创建或回读失败时不能假定备份完整，保留现场并独立核对。独立文件只处理与预期哈希相符的副本。已有规则与已核实备份一致且无标记时，排除原因后再决定是否移走备份并重试。若正好是原文加完整块而缺 Skill，可补齐已验证的 Skill 或按卸载 Case B 回退。任何其他差异均先人工恢复。


The snippets check their targets first, but the changes themselves are ordinary file operations performed one after another — they are **not** a transaction and no snippet can guarantee all-or-nothing behaviour if the process is interrupted, a file is locked, or a disk error occurs after the first write. A partial state is possible and is never reported as success. What you may be left with, and how to recover:

| Stopped during | What may exist afterwards | How to recover |
|---|---|---|
| WorkBuddy / OmicOS copying | the rule file copied but the skill missing, or vice versa | compare each target with the hashes in section 1: files matching AAM's hash are AAM's own copies (remove them with [UNINSTALL.md](UNINSTALL.md)); targets that do not exist need nothing; never delete files whose hash differs |
| Codex append, before/after the backup step | `AGENTS.md.before-aam.bak` created and verified but no block appended; or the block appended and verified but the skill missing; or a partial write/verification failure | keep the backup. If copying or verification failed, do not assume it is complete. Check it independently before recovery. Compare `AGENTS.md` with the backup: if identical (no block), inspect the inferred cause, remove the backup manually only after confirming it is your original, then re-run the install; if it is exactly backup + AAM block and the skill is missing, copy only the skill file (verified against section 1) or finish with UNINSTALL Case B; if it differs otherwise, stop and recover by hand — do not blindly re-run. The verified backup is kept and its removal is your manual decision |
| Codex no-`AGENTS.md` path | `AGENTS.md` copied but the skill missing | copy the skill file as in the snippet, or remove the `AGENTS.md` that matches the AAM rule hash with the UNINSTALL Case A procedure |

After a partial failure, **do not assume re-running the same snippet will finish the job**: each snippet re-checks hashes/existence before touching anything, and it stops if the saved state no longer matches its preconditions (for example after `AGENTS.md` was already restored or a block was already removed). Inspect the files and the `.before-aam.bak` backup first; re-run only when the relevant preconditions still match, otherwise complete the remaining removal by hand as described in [UNINSTALL.md](UNINSTALL.md) §7. When in doubt, keep everything and inspect before deleting anything.

## 7. What installation does not do · 7. 安装边界

AAM 只提供文本。无需构建、依赖管理器或后台服务，不注册自动化、挂钩或定时任务，不自行联网或清理资产。宿主自身可能联网和记录状态。


- Does not overwrite, move or delete existing rules, skills, memories, settings, project files or an existing `.before-aam.bak` backup. It never deletes an existing `AGENTS.md`: the Codex append procedure keeps your file, verifies a backup, and appends a marked block — do not delete your `AGENTS.md` to fit another procedure.
- Does not convert or transcode `AGENTS.md`: the Codex append procedure writes only to UTF-8 files (with or without BOM) and stops on UTF-16 or invalid UTF-8 instead of appending to them.
- Does not register automations, scheduled jobs, hooks or background services.
- Does not change permissions, sandbox mode, approval policy, ACLs, environment variables or registry values.
- Does not grant the agent any new tool or authority; AAM is text the model may follow.
- Does not require network access, Python, Node or any package manager.

## 8. POSIX notes (macOS / Linux hosts) — untested, incomplete guidance only · 8. macOS 与 Linux 提示

下方 POSIX 示例未经验证且不完整，没有对应的自动卸载片段。逐项确认目录、已有目标、备份和复制结果。不同系统的 `cp -n` 行为可能不同。macOS 可用 `shasum -a 256` 核验。已有规则只能先独立备份，再用编辑器按相同标记追加 UTF-8 内容。


> **Not tested.** None of the commands below has been executed or verified by the maintainers on macOS or Linux, and no macOS/Linux host was tested. They are best-effort notes, **not** equivalents of the Windows procedures above: they cover only WorkBuddy project-scope copying and the Codex project-skill copy. There is **no POSIX uninstall/rollback snippet** — apply the same rules as [UNINSTALL.md](UNINSTALL.md) by hand. The Windows PowerShell snippets were executed only on Windows PowerShell 5.1; PowerShell 7 and other shells are untested. The POSIX notes only add fail-fast shell defaults (`set -e`); they do not include the Windows snippets' source-hash checks, post-write verification or fault-injection evidence, so treat them as incomplete guidance.
>
> **Hash command on macOS.** `sha256sum` is common on Linux but is not present by default on macOS; use `shasum -a 256 <file>` (or `openssl dgst -sha256 <file>`) there instead. `cp -n`, `mkdir -p` and shell details differ across platforms — check each result and never overwrite an existing file.

```bash
set -e
repo=/path/to/agent-asset-manager
proj=/path/to/your-project

# WorkBuddy project scope
rule="$proj/.codebuddy/rules/agent-asset-rules.md"
skill="$proj/.workbuddy/skills/agent-asset-manager/SKILL.md"
if [ -e "$rule" ] || [ -e "$skill" ]; then echo "target exists; stop and compare SHA-256"; exit 1; fi
mkdir -p "$(dirname "$rule")" "$(dirname "$skill")"
cp -n "$repo/rules/AGENT-ASSET-RULES.md" "$rule" || exit 1
cp -n "$repo/skills/agent-asset-manager/SKILL.md" "$skill" || exit 1
sha256sum "$rule" "$skill"

# Codex project skill (rule: copy rule file to AGENTS.md if absent, else append a marked block)
skill="$proj/.agents/skills/agent-asset-manager/SKILL.md"
if [ -e "$skill" ] || [ -e "$proj/AGENTS.md.before-aam.bak" ]; then echo "target or backup exists; stop"; exit 1; fi
mkdir -p "$(dirname "$skill")"
cp -n "$repo/skills/agent-asset-manager/SKILL.md" "$skill" || exit 1
```

For Codex with an existing `AGENTS.md`, back it up once (`cp -n AGENTS.md AGENTS.md.before-aam.bak`) and append the rule text between the same BEGIN/END markers using your editor; never overwrite an existing backup. Keep the file UTF-8 (a BOM is fine); do not append to a UTF-16 file. All of these POSIX notes are untested (see the note above); on macOS use `shasum -a 256` instead of `sha256sum`.

Next: [UNINSTALL.md](UNINSTALL.md) · [USAGE_EXAMPLES.md](USAGE_EXAMPLES.md)
