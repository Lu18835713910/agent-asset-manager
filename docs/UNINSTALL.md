# Uninstallation and rollback · 卸载与回退

依照安装方式选择下方对应的完整脚本，在独立 Windows PowerShell 5.1 会话中一次执行，错误后不要继续逐行运行。暂停并发编辑，先独立保存当前用户内容，尤其是安装后添加的笔记。仅在普通本地路径操作，避开所有链接、目录联接和重解析点。每个目标均须先核对身份。仅移除已核实的文件和确实为空的技能目录，不递归删除。写入并非事务，出错时按第 7 节检查。


Choose the procedure for the original installation mode. Preserve an independent copy of current user edits before rewriting. Pause concurrent edits. Run the selected complete snippet as one script in a dedicated Windows PowerShell 5.1 session. Never delete a pre-existing AGENTS.md. Remove only verified AAM content.

> **Four rules for a safe uninstall**
> 1. **Check first, change later.** Each snippet first verifies **every** target it is about to delete or modify: the rule file, `SKILL.md`, `AGENTS.md`, and (for Codex) that the marked block body is still exactly AAM's rule text and that the backup relation holds. If any check fails, the snippet stops **before the first deletion or write** — a second conflicting file never leaves the first one already deleted.
> 2. **Remove the AAM file, not the folder.** Only a single `SKILL.md` whose SHA-256 matches AAM's is deleted, and its `agent-asset-manager` folder is removed **only if it is now empty**. Nothing is deleted recursively. Anything you added inside that folder stays.
> 3. **Never restore an old backup over newer edits — and never delete a backup automatically.** `AGENTS.md.before-aam.bak` is restored only when the current `AGENTS.md` is byte-for-byte the backup plus AAM's marked block. If you edited `AGENTS.md` after installing, or the backup cannot be confirmed as AAM's untouched copy, only the AAM block (or the created-rule prefix) is removed and the backup is **kept** for you to inspect and delete yourself. After a verified restore the backup is **also kept** for your review — the snippets never delete it. If you edited anything **inside** the marked block itself, the snippet stops before changing anything (nothing is deleted, the backup is kept) and asks you to inspect the block by hand.
> 4. **No atomicity guarantee.** The pre-checks run before any change, but the deletions and writes themselves are separate file operations. Each step stops the snippet on a failed read/copy/write/delete or failed post-step verification; changes already made are not rolled back automatically. Re-running the same snippet is **not** a general recovery — pre-checks may stop once `AGENTS.md` was already restored or rewritten. Inspect the state first and follow section 7.

Expected `v1.1.0` AAM hashes (the same as in [INSTALL.md](INSTALL.md); if uninstalling an earlier `v1.0.0` copy, use `cd424491...` / `9c536857...` and `<!-- AAM v0.2.3-T3 BEGIN/END -->`):

```text
rule   AGENT-ASSET-RULES.md             2dcbf3156af4c89ce08b54710740a7fa2936180e371be4d00fbab1b1f48a15bb
skill  SKILL.md                         67b8cc7571f7790935159d9b9c5c40987459866f74489252f6b7fe4a53da9183
plugin antigravity-plugin/plugin.json   5f121a8ea47bd51905ba931e74bdb9061abeff2ce629eca10596407b773695a8
```

**Encoding and BOM:** the snippets handle `AGENTS.md` as UTF-8 bytes — with or without a UTF-8 BOM. A BOM is preserved when the block (or rule prefix) is removed; UTF-16 or invalid UTF-8 files are refused with no change instead of being rewritten or garbled.

**Path assumption and loading source:** these snippets assume ordinary local files and directories. Do not run them if the project/workspace, any parent directory, a target file, or the `agent-asset-manager` folder is a symbolic link, junction, or other reparse point — operations would follow it outside the project. Network shares, cloud placeholders and very long paths are untested. After removal, verify in a **new session** using the host-reported source/context: a skill name disappearing from a list is not proof by itself when another copy exists at a different scope (and the host may report sources differently). These snippets were executed only on Windows PowerShell 5.1 against synthetic sandboxes — see [INSTALL.md](INSTALL.md) §8 for the untested POSIX note (there is no POSIX uninstall snippet).

## 1. What to remove · 1. 确认卸载对象

根据下表确认宿主、范围和实际路径。用上方哈希表验证独立文件。已有用户规则不能整份删除，UTF-8 文件保留 BOM。无法确认身份、编码或改动来源时停止并手工比较。


| Host | Scope | Remove (after the pre-check passes) |
|---|---|---|
| Antigravity | Project / User | Verify SHA-256 of `plugin.json`, `rules\AGENTS.md`, and `skills\agent-asset-manager\SKILL.md` inside `.agents\plugins\agent-asset-manager` (or `%USERPROFILE%\.gemini\config\plugins\agent-asset-manager`), delete those 3 files, and remove empty subfolders one by one (never recursively). |
| WorkBuddy | Project | the file `.codebuddy\rules\agent-asset-rules.md` (SHA-256 must match AAM's) and the file `.workbuddy\skills\agent-asset-manager\SKILL.md` (SHA-256 must match AAM's); then remove the `agent-asset-manager` folder only if it is empty |
| WorkBuddy | User | `%USERPROFILE%\.workbuddy\rules\agent-asset-rules.md` and `%USERPROFILE%\.workbuddy\skills\agent-asset-manager\SKILL.md`, same hash and empty-folder conditions |
| Codex | Project | a created `AGENTS.md` only if byte-identical to the AAM rule; an appended block (verified backup restore when untouched, otherwise block-only removal — the backup is **always kept**); and `.agents\skills\agent-asset-manager\SKILL.md`, folder only if empty |
| Codex | User | `%USERPROFILE%\.codex\AGENTS.md` (created file or marked block only) and `%USERPROFILE%\.agents\skills\agent-asset-manager\SKILL.md`, folder only if empty |
| OmicOS | Workspace | the file `skills\agent-asset-manager\SKILL.md` inside the workspace; folder only if empty |
| OmicOS | User (optional installs) | `%USERPROFILE%\.omicos\AGENTS.md` (created file or marked block only); if you used a global skill root: the `agent-asset-manager` folder there under the same hash/empty-folder rules, then restore `OMICOS_SKILL_ROOTS` to its previous value and restart OmicOS |

## 2. WorkBuddy · 2. WorkBuddy

项目级按下方脚本核验两个目标并依次移除，用户级使用本节的路径替换。保留用户文件和非空目录。只有确认父目录原本为此次安装单独创建且现已为空时才考虑手工移除。


```powershell
$ErrorActionPreference = 'Stop'
$proj         = "C:\path\to\your-project"
$rule         = Join-Path $proj ".codebuddy\rules\agent-asset-rules.md"
$skillDir     = Join-Path $proj ".workbuddy\skills\agent-asset-manager"
$skillMd      = Join-Path $skillDir "SKILL.md"
$aamRuleHash  = "2dcbf3156af4c89ce08b54710740a7fa2936180e371be4d00fbab1b1f48a15bb"
$aamSkillHash = "67b8cc7571f7790935159d9b9c5c40987459866f74489252f6b7fe4a53da9183"

# --- Pre-check EVERY target before deleting anything. Any mismatch stops the snippet with nothing changed. ---
if (Test-Path -LiteralPath $rule) {
    if ((Get-FileHash -Algorithm SHA256 -LiteralPath $rule).Hash.ToLowerInvariant() -ne $aamRuleHash) {
        throw "Pre-check failed: the rule file is not AAM's copy (hash differs). Nothing was deleted or modified; inspect it."
    }
}
if (Test-Path -LiteralPath $skillMd) {
    if ((Get-FileHash -Algorithm SHA256 -LiteralPath $skillMd).Hash.ToLowerInvariant() -ne $aamSkillHash) {
        throw "Pre-check failed: SKILL.md is not AAM's copy (hash differs). Nothing was deleted or modified; inspect it."
    }
}

# --- All pre-checks passed: delete only AAM's own files one at a time, verify each removal, then the folder only if empty. Never -Recurse. ---
if (Test-Path -LiteralPath $rule) {
    try { Remove-Item -LiteralPath $rule -ErrorAction Stop } catch { throw "Deleting the rule file failed; no further deletions were attempted. Inspect $rule and section 7: $($_.Exception.Message)" }
    if (Test-Path -LiteralPath $rule) { throw "Post-delete verification failed: $rule still exists. No further deletions were attempted; inspect and follow section 7." }
}
if (Test-Path -LiteralPath $skillMd) {
    try { Remove-Item -LiteralPath $skillMd -ErrorAction Stop } catch { throw "Deleting SKILL.md failed; the rule file may already be removed. No folder removal was attempted; inspect the remaining files and follow section 7: $($_.Exception.Message)" }
    if (Test-Path -LiteralPath $skillMd) { throw "Post-delete verification failed: $skillMd still exists; the folder was not removed. Inspect and follow section 7." }
}
if ((Test-Path -LiteralPath $skillDir) -and -not (Get-ChildItem -LiteralPath $skillDir -Force)) {
    try { Remove-Item -LiteralPath $skillDir -ErrorAction Stop } catch { throw "Removing the empty AAM skill folder failed; only AAM's files were removed. Inspect $skillDir and section 7: $($_.Exception.Message)" }
    if (Test-Path -LiteralPath $skillDir) { throw "Post-delete verification failed: $skillDir still exists. Inspect and follow section 7." }
}
```

For **user scope**, use `$env:USERPROFILE` instead of `$proj`:

```powershell
$rule     = Join-Path $env:USERPROFILE ".workbuddy\rules\agent-asset-rules.md"
$skillDir = Join-Path $env:USERPROFILE ".workbuddy\skills\agent-asset-manager"
```

If `.workbuddy\skills\agent-asset-manager` still exists afterwards, it contains files that are not AAM's (for example your own notes) — only AAM's `SKILL.md` was removed, and the folder was kept. Review those files yourself; do not delete the folder recursively. The same applies to any subfolders you added.

If you created `.codebuddy\rules`, `.codebuddy`, `.workbuddy\skills` or `.workbuddy` solely for AAM and they are now empty, you may remove them one by one, innermost first — only if `Get-ChildItem` shows nothing inside. Leave them if anything else lives there.

## 3. Codex · 3. Codex

按原始安装方式三选一。切勿对用户原有的 `AGENTS.md` 执行 Case A。

- **A** 由 AAM 新建且仍与冻结规则逐字节一致。核验后才可删除。
- **A-2** 由 AAM 新建，后面增加了笔记。先保存当前副本。仅在前缀完整匹配时移除前缀，保留用户内容、空行和 BOM。此模式没有安装前备份。
- **B** 在原有文件中追加。核验标记块正文、Skill 及备份关系。当前文件完全等于备份加原块才恢复备份，否则只移除完整块。标记丢失或块内有编辑时停止。写回后回读验证，保留备份供复核。确认无误后再自行决定是否移除备份。

用户级卸载请按本节末的说明替换对应目标、备份和 Skill 目录。保留其他项目规则。


### Case A — AAM created `AGENTS.md` (there was no file before)

```powershell
$ErrorActionPreference = 'Stop'
$repo         = "C:\path\to\agent-asset-manager"
$proj         = "C:\path\to\your-project"
$agents       = Join-Path $proj "AGENTS.md"
$skillDir     = Join-Path $proj ".agents\skills\agent-asset-manager"
$skillMd      = Join-Path $skillDir "SKILL.md"
$aamRuleHash  = "2dcbf3156af4c89ce08b54710740a7fa2936180e371be4d00fbab1b1f48a15bb"
$aamSkillHash = "67b8cc7571f7790935159d9b9c5c40987459866f74489252f6b7fe4a53da9183"

# --- Pre-check EVERY target before deleting anything. Any mismatch stops the snippet with nothing changed. ---
if (Test-Path -LiteralPath $agents) {
    if ((Get-FileHash -Algorithm SHA256 -LiteralPath $agents).Hash.ToLowerInvariant() -ne $aamRuleHash) {
        throw "Pre-check failed: AGENTS.md has other content (hash differs). Nothing was deleted or modified; use the edited-file procedure below, or remove the AAM text by hand."
    }
}
if (Test-Path -LiteralPath $skillMd) {
    if ((Get-FileHash -Algorithm SHA256 -LiteralPath $skillMd).Hash.ToLowerInvariant() -ne $aamSkillHash) {
        throw "Pre-check failed: SKILL.md is not AAM's copy (hash differs). Nothing was deleted or modified; inspect it."
    }
}

# --- All pre-checks passed: delete AGENTS.md (only while still identical to the AAM rule), verify, then delete AAM's SKILL.md and empty folder. ---
if (Test-Path -LiteralPath $agents) {
    try { Remove-Item -LiteralPath $agents -ErrorAction Stop } catch { throw "Deleting AGENTS.md failed; no further deletions were attempted. Nothing was changed; inspect and follow section 7: $($_.Exception.Message)" }
    if (Test-Path -LiteralPath $agents) { throw "Post-delete verification failed: $agents still exists. No further deletions were attempted; inspect and follow section 7." }
}
if (Test-Path -LiteralPath $skillMd) {
    try { Remove-Item -LiteralPath $skillMd -ErrorAction Stop } catch { throw "Deleting SKILL.md failed; AGENTS.md may already be removed. No folder removal was attempted; inspect the remaining files and follow section 7: $($_.Exception.Message)" }
    if (Test-Path -LiteralPath $skillMd) { throw "Post-delete verification failed: $skillMd still exists; the folder was not removed. Inspect and follow section 7." }
}
if ((Test-Path -LiteralPath $skillDir) -and -not (Get-ChildItem -LiteralPath $skillDir -Force)) {
    try { Remove-Item -LiteralPath $skillDir -ErrorAction Stop } catch { throw "Removing the empty AAM skill folder failed; only AAM's files were removed. Inspect $skillDir and section 7: $($_.Exception.Message)" }
    if (Test-Path -LiteralPath $skillDir) { throw "Post-delete verification failed: $skillDir still exists. Inspect and follow section 7." }
}
```

### Case A-2 — AAM created `AGENTS.md` and you later added your own notes

There is no marked block and no backup in this case. Only the AAM rule text at the top — the exact bytes copied at install — is removed; everything you added after it (including any blank lines at the start of your notes, or a UTF-8 BOM your editor added) is kept byte for byte:

```powershell
$ErrorActionPreference = 'Stop'
$repo         = "C:\path\to\agent-asset-manager"
$proj         = "C:\path\to\your-project"
$agents       = Join-Path $proj "AGENTS.md"
$skillDir     = Join-Path $proj ".agents\skills\agent-asset-manager"
$skillMd      = Join-Path $skillDir "SKILL.md"
$aamRuleHash  = "2dcbf3156af4c89ce08b54710740a7fa2936180e371be4d00fbab1b1f48a15bb"
$aamSkillHash = "67b8cc7571f7790935159d9b9c5c40987459866f74489252f6b7fe4a53da9183"

# --- Pre-check EVERY target before changing anything. ---
try { $bytes = [IO.File]::ReadAllBytes($agents) } catch { throw "Pre-check failed: AGENTS.md could not be read. Nothing was deleted or modified; inspect it and the path. $($_.Exception.Message)" }
$hasBom = ($bytes.Length -ge 3) -and ($bytes[0] -eq 0xEF) -and ($bytes[1] -eq 0xBB) -and ($bytes[2] -eq 0xBF)
$off    = 0
if ($hasBom) { $off = 3 }
$utf8 = [Text.UTF8Encoding]::new($false, $true)   # strict UTF-8; throws on invalid bytes / UTF-16
try { $text = $utf8.GetString($bytes, $off, $bytes.Length - $off) } catch {
    throw "Pre-check failed: AGENTS.md is not valid UTF-8 (it may be UTF-16). Nothing was deleted or modified; inspect it and remove the AAM rule by hand."
}
# Remove ONLY the exact rule bytes at the start (no trailing whitespace/newline stripping): blank lines or notes you added stay.
$srcRule = Join-Path $repo "rules\AGENT-ASSET-RULES.md"
try { $ruleBytes = [IO.File]::ReadAllBytes($srcRule) } catch { throw "Pre-check failed: the AAM source rule file could not be read ($srcRule). Nothing was deleted or modified. $($_.Exception.Message)" }
$sha = [Security.Cryptography.SHA256]::Create()
if ([BitConverter]::ToString($sha.ComputeHash($ruleBytes)).Replace('-', '').ToLowerInvariant() -ne $aamRuleHash) {
    throw "Pre-check failed: the AAM source rule file does not match the expected SHA-256. Nothing was deleted or modified; verify your repository copy."
}
$ruleText = $utf8.GetString($ruleBytes)
$rx = [regex]::new("^" + [regex]::Escape($ruleText), "Singleline")
if (-not $rx.IsMatch($text)) {
    throw "Pre-check failed: AGENTS.md does not start with the exact AAM rule text. Nothing was deleted or modified; remove the AAM rule by hand."
}
if (Test-Path -LiteralPath $skillMd) {
    if ((Get-FileHash -Algorithm SHA256 -LiteralPath $skillMd).Hash.ToLowerInvariant() -ne $aamSkillHash) {
        throw "Pre-check failed: SKILL.md is not AAM's copy (hash differs). Nothing was deleted or modified; inspect it."
    }
}

# --- All pre-checks passed: strip only the AAM rule prefix (keep your notes, keep BOM), verify the rewrite, then delete AAM's SKILL.md. ---
$newBytes = $utf8.GetBytes($rx.Replace($text, "", 1))
if ($hasBom) {
    $out = New-Object byte[] ($newBytes.Length + 3)
    $out[0] = 0xEF; $out[1] = 0xBB; $out[2] = 0xBF
    [Array]::Copy($newBytes, 0, $out, 3, $newBytes.Length)
} else {
    $out = $newBytes
}
try { [IO.File]::WriteAllBytes($agents, $out) } catch {
    throw "Rewrite failed for AGENTS.md; SKILL.md was not deleted. Inspect AGENTS.md and recover by hand (or from your own notes/history) before retrying. $($_.Exception.Message)"
}
try { $afterBytes = [IO.File]::ReadAllBytes($agents) } catch {
    throw "Post-rewrite verification could not read AGENTS.md; SKILL.md was not deleted. Inspect AGENTS.md and recover by hand. $($_.Exception.Message)"
}
if (($afterBytes.Length -ne $out.Length) -or ([Convert]::ToBase64String($afterBytes) -cne [Convert]::ToBase64String($out))) {
    throw "Post-rewrite verification failed: AGENTS.md does not equal the expected content with only the AAM rule prefix removed. SKILL.md was not deleted; inspect AGENTS.md and recover by hand."
}
if (Test-Path -LiteralPath $skillMd) {
    try { Remove-Item -LiteralPath $skillMd -ErrorAction Stop } catch {
        throw "Deleting SKILL.md failed after AGENTS.md was rewritten. Inspect the remaining files and follow section 7. $($_.Exception.Message)"
    }
    if (Test-Path -LiteralPath $skillMd) {
        throw "Post-delete verification failed: SKILL.md still exists. Inspect it and follow section 7."
    }
}
if ((Test-Path -LiteralPath $skillDir) -and -not (Get-ChildItem -LiteralPath $skillDir -Force)) {
    try { Remove-Item -LiteralPath $skillDir -ErrorAction Stop } catch {
        throw "Removing the empty AAM skill folder failed; only AAM's files were removed. Inspect $skillDir and section 7. $($_.Exception.Message)"
    }
    if (Test-Path -LiteralPath $skillDir) {
        throw "Post-delete verification failed: the empty AAM skill folder still exists. Inspect and follow section 7."
    }
}
```

### Case B — AAM appended a marked block to an existing `AGENTS.md`

```powershell
$ErrorActionPreference = 'Stop'
$repo         = "C:\path\to\agent-asset-manager"
$proj         = "C:\path\to\your-project"
$agents       = Join-Path $proj "AGENTS.md"
$bak          = "$agents.before-aam.bak"
$skillDir     = Join-Path $proj ".agents\skills\agent-asset-manager"
$skillMd      = Join-Path $skillDir "SKILL.md"
$begin        = "<!-- AAM v1.1.0 BEGIN -->"
$end          = "<!-- AAM v1.1.0 END -->"
$aamRuleHash  = "2dcbf3156af4c89ce08b54710740a7fa2936180e371be4d00fbab1b1f48a15bb"
$aamSkillHash = "67b8cc7571f7790935159d9b9c5c40987459866f74489252f6b7fe4a53da9183"

# --- Pre-check EVERY target before changing anything: AGENTS.md is readable UTF-8, the block exists AND its body is still AAM's exact rule text, SKILL.md is AAM's. ---
try { $curBytes = [IO.File]::ReadAllBytes($agents) } catch { throw "Pre-check failed: AGENTS.md could not be read. Nothing was deleted or modified; inspect it and the path. $($_.Exception.Message)" }
$hasBom   = ($curBytes.Length -ge 3) -and ($curBytes[0] -eq 0xEF) -and ($curBytes[1] -eq 0xBB) -and ($curBytes[2] -eq 0xBF)
$off      = 0
if ($hasBom) { $off = 3 }
$utf8 = [Text.UTF8Encoding]::new($false, $true)   # strict UTF-8; throws on invalid bytes / UTF-16
try { $curText = $utf8.GetString($curBytes, $off, $curBytes.Length - $off) } catch {
    throw "Pre-check failed: AGENTS.md is not valid UTF-8 (it may be UTF-16). Nothing was deleted or modified; inspect it and remove the AAM block by hand."
}
$srcRule = Join-Path $repo "rules\AGENT-ASSET-RULES.md"
try { $ruleBytes = [IO.File]::ReadAllBytes($srcRule) } catch { throw "Pre-check failed: the AAM source rule file could not be read ($srcRule). Nothing was deleted or modified. $($_.Exception.Message)" }
$sha = [Security.Cryptography.SHA256]::Create()
if ([BitConverter]::ToString($sha.ComputeHash($ruleBytes)).Replace('-', '').ToLowerInvariant() -ne $aamRuleHash) {
    throw "Pre-check failed: the AAM source rule file does not match the expected SHA-256. Nothing was deleted or modified; verify your repository copy."
}
$ruleText = $utf8.GetString($ruleBytes).TrimEnd()
$rx = [regex]::new("(?s)\r?\n?" + [regex]::Escape($begin) + "\r?\n(.*?)\r?\n" + [regex]::Escape($end) + "\r?\n?", "Singleline")
$bm = $rx.Match($curText)
if (-not $bm.Success) {
    throw "Pre-check failed: AAM block not found in AGENTS.md. Nothing was deleted or modified; inspect it (and the backup, if present) manually."
}
# The block BODY must still be exactly AAM's rule text. If anything inside the block was edited, stop and keep everything.
if ($bm.Groups[1].Value -cne $ruleText) {
    throw "Pre-check failed: the AAM block body in AGENTS.md was modified (it no longer equals the exact AAM rule text). Nothing was deleted or modified; inspect the block and remove only what you intend to by hand."
}
if (Test-Path -LiteralPath $skillMd) {
    if ((Get-FileHash -Algorithm SHA256 -LiteralPath $skillMd).Hash.ToLowerInvariant() -ne $aamSkillHash) {
        throw "Pre-check failed: SKILL.md is not AAM's copy (hash differs). Nothing was deleted or modified; inspect it."
    }
}

# Is AGENTS.md still exactly "backup + AAM block"? ONLY this byte-exact relation confirms that the backup is
# AAM's untouched pre-install copy and that nothing was added since installing.
$restoreOk = $false
$old = $null
if (Test-Path -LiteralPath $bak) {
    try { $old = [IO.File]::ReadAllBytes($bak) } catch { throw "Pre-check failed: the backup file could not be read ($bak). Nothing was deleted or modified; inspect it by hand. $($_.Exception.Message)" }
    $suffix   = [Text.UTF8Encoding]::new($false).GetBytes("`r`n$begin`r`n$ruleText`r`n$end`r`n")
    $expected = New-Object byte[] ($old.Length + $suffix.Length)
    [Array]::Copy($old, 0, $expected, 0, $old.Length)
    [Array]::Copy($suffix, 0, $expected, $old.Length, $suffix.Length)
    if (($curBytes.Length -eq $expected.Length) -and ([Convert]::ToBase64String($curBytes) -ceq [Convert]::ToBase64String($expected))) {
        $restoreOk = $true
    }
}

# --- All pre-checks passed: either verified restore (the backup is kept), or block-only removal that keeps the backup. ---
if ($restoreOk) {
    # Confirmed: AGENTS.md is unchanged since install and the backup is its exact pre-install bytes. Restore, verify, and keep the backup.
    try { [IO.File]::WriteAllBytes($agents, $old) } catch {
        throw "Restore write failed for AGENTS.md; SKILL.md was not deleted and the backup $bak was kept. Inspect AGENTS.md and restore from the backup by hand, then follow section 7. $($_.Exception.Message)"
    }
    try { $afterRestore = [IO.File]::ReadAllBytes($agents) } catch {
        throw "Post-restore verification could not read AGENTS.md; SKILL.md was not deleted and the backup $bak was kept. Inspect AGENTS.md and follow section 7. $($_.Exception.Message)"
    }
    if (($afterRestore.Length -ne $old.Length) -or ([Convert]::ToBase64String($afterRestore) -cne [Convert]::ToBase64String($old))) {
        throw "Post-restore verification failed: AGENTS.md does not equal the backup bytes. SKILL.md was not deleted and the backup $bak was kept. Follow section 7 to recover."
    }
    Write-Output "Restored AGENTS.md from the verified backup. The backup was kept for review: $bak - delete it yourself once you no longer need it."
} else {
    # Edited since install, or the backup cannot be confirmed as AAM's untouched copy.
    # Do NOT restore the backup and do NOT delete it: remove only the marked block, keep your edits and the backup.
    $newBytes = $utf8.GetBytes($rx.Replace($curText, "", 1))
    if ($hasBom) {
        $out = New-Object byte[] ($newBytes.Length + 3)
        $out[0] = 0xEF; $out[1] = 0xBB; $out[2] = 0xBF
        [Array]::Copy($newBytes, 0, $out, 3, $newBytes.Length)
    } else {
        $out = $newBytes
    }
    try { [IO.File]::WriteAllBytes($agents, $out) } catch {
        throw "Block-removal rewrite failed for AGENTS.md; SKILL.md was not deleted. The backup (if present) was not changed; inspect AGENTS.md and follow section 7. $($_.Exception.Message)"
    }
    try { $afterRewrite = [IO.File]::ReadAllBytes($agents) } catch {
        throw "Post-rewrite verification could not read AGENTS.md; SKILL.md was not deleted. Follow section 7. $($_.Exception.Message)"
    }
    if (($afterRewrite.Length -ne $out.Length) -or ([Convert]::ToBase64String($afterRewrite) -cne [Convert]::ToBase64String($out))) {
        throw "Post-rewrite verification failed: AGENTS.md does not equal the expected content with only the AAM block removed. SKILL.md was not deleted; the backup (if present) was kept. Follow section 7 to recover by hand."
    }
    if (Test-Path -LiteralPath $bak) {
        Write-Output "Kept the backup for manual review: $bak - it could not be confirmed as AAM's untouched pre-install copy, so it was neither restored nor deleted. Inspect it and delete it yourself once you no longer need it."
    }
}

# Delete only AAM's SKILL.md (pre-checked above), verify, and remove its folder only if it is now empty.
if (Test-Path -LiteralPath $skillMd) {
    try { Remove-Item -LiteralPath $skillMd -ErrorAction Stop } catch {
        throw "Deleting SKILL.md failed; AGENTS.md was already updated and the backup (if present) was kept. Inspect the remaining files and follow section 7. $($_.Exception.Message)"
    }
    if (Test-Path -LiteralPath $skillMd) {
        throw "Post-delete verification failed: SKILL.md still exists; the folder was not removed. Inspect and follow section 7."
    }
}
if ((Test-Path -LiteralPath $skillDir) -and -not (Get-ChildItem -LiteralPath $skillDir -Force)) {
    try { Remove-Item -LiteralPath $skillDir -ErrorAction Stop } catch {
        throw "Removing the empty AAM skill folder failed; only AAM's files were removed. Inspect $skillDir and section 7. $($_.Exception.Message)"
    }
    if (Test-Path -LiteralPath $skillDir) {
        throw "Post-delete verification failed: the empty AAM skill folder still exists. Inspect and follow section 7."
    }
}
```

### User scope

The same cases apply to `%USERPROFILE%\.codex\AGENTS.md` and `%USERPROFILE%\.agents\skills\agent-asset-manager\`. If you added the block to `AGENTS.override.md` instead, remove it from that file.

**Notes on Case B results.** In the verified-restore branch the backup is **not deleted** — it is kept for your review because it is your original pre-install bytes; confirm `AGENTS.md` equals it, then delete it yourself. The snippet re-reads and verifies `AGENTS.md` after restoring or rewriting it, and stops before touching `SKILL.md` if any read, copy, write or verification step fails. Once `AGENTS.md` has been restored or had its block removed, re-running Case B stops at "AAM block not found"; if `SKILL.md` is still present, verify its SHA-256 equals AAM's and delete only that file (and its folder only if empty) by hand — see section 7.

## 4. OmicOS · 4. OmicOS

只移除哈希匹配的工作区 Skill，目录非空则保留。重新扫描工作区。用户级规则须按独立文件或追加块分别核验。若曾设置技能根，按原记录恢复环境变量并重启。仍出现同名 Skill 时检查其他根，不删除无关副本。


```powershell
$ErrorActionPreference = 'Stop'
$ws           = "C:\path\to\your-omicos-workspace"
$skillDir     = Join-Path $ws "skills\agent-asset-manager"
$skillMd      = Join-Path $skillDir "SKILL.md"
$aamSkillHash = "67b8cc7571f7790935159d9b9c5c40987459866f74489252f6b7fe4a53da9183"

# --- Pre-check the target before deleting anything. ---
if (Test-Path -LiteralPath $skillMd) {
    if ((Get-FileHash -Algorithm SHA256 -LiteralPath $skillMd).Hash.ToLowerInvariant() -ne $aamSkillHash) {
        throw "Pre-check failed: SKILL.md is not AAM's copy (hash differs). Nothing was deleted or modified; inspect it."
    }
}

# --- Pre-check passed: delete only SKILL.md, verify, then the folder only if it is now empty. Never -Recurse. ---
if (Test-Path -LiteralPath $skillMd) {
    try { Remove-Item -LiteralPath $skillMd -ErrorAction Stop } catch { throw "Deleting SKILL.md failed; no further deletions were attempted. Inspect $skillMd and section 7: $($_.Exception.Message)" }
    if (Test-Path -LiteralPath $skillMd) { throw "Post-delete verification failed: $skillMd still exists; the folder was not removed. Inspect and follow section 7." }
}
if ((Test-Path -LiteralPath $skillDir) -and -not (Get-ChildItem -LiteralPath $skillDir -Force)) {
    try { Remove-Item -LiteralPath $skillDir -ErrorAction Stop } catch { throw "Removing the empty AAM skill folder failed; only SKILL.md was removed. Inspect $skillDir and section 7: $($_.Exception.Message)" }
    if (Test-Path -LiteralPath $skillDir) { throw "Post-delete verification failed: $skillDir still exists. Inspect and follow section 7." }
}
```

Then click **Rescan workspace** on the Skills page and check that the workspace copy you removed is no longer discovered/listed there. A name absent from the list only reflects that copy's discovery state and does not prove which copy a session actually loads (another scope or skill root may still supply it); check the source path or session metadata where the host reports it, otherwise record the loaded source as not observable. If you had also installed the optional user-scope rule `%USERPROFILE%\.omicos\AGENTS.md`, delete it only when its SHA-256 equals AAM's rule (or remove the marked block); if it contains your own rules too, remove only the AAM block and keep the rest. If you used an `OMICOS_SKILL_ROOTS` global root, remove the `agent-asset-manager` folder from that root under the same hash and empty-folder rules, restore the variable to its previous value, and fully restart OmicOS.

**Shadowed workspace skills and host records.** If a higher-priority global skill already supplies `agent-asset-manager` (for example through `OMICOS_SKILL_ROOTS`), OmicOS reports the workspace copy as `duplicate_name` and keeps loading the global copy; deleting the workspace `SKILL.md` does not remove the global skill — use the path of the skill you actually intend to remove. Normal OmicOS flows also keep host-managed metadata and logs after workspace/conversation cleanup (e.g. an ownership entry and a session trajectory JSONL under `%USERPROFILE%\.omicos\`); those are host records, not AAM files, and the snippets do not remove them (see §5).

## 5. Verify the rollback · 5. 核对回退

新建会话，检查磁盘目标、宿主列表和实际加载来源。名称出现或消失只反映发现状态。缺少元数据时记为不可观测。检查原有文件、用户新增内容及备份。工作区信任、会话、绑定及轨迹记录可能继续由宿主管理，勿手工修改宿主状态库。


1. Start a **new** session / conversation (running sessions keep what they loaded).
2. **File installation check:** confirm the AAM files/block were removed from disk (the snippets verify each deletion). This proves removal of that copy only.
3. **Host discovery vs actual loading:** check that the removed copy is no longer listed/discovered in the host (OmicOS: click **Rescan workspace**; WorkBuddy/Codex: new session). A name appearing in or disappearing from a list reflects discovery only — it does not prove which copy (if any) was loaded into a session, since another scope or skill root may still supply a copy. Where the host reports a source path or session instruction metadata, use it; otherwise record the actual loaded source as not observable.
4. Optional integrity check: your pre-existing files are untouched. If `AGENTS.md` was restored from a verified backup, its bytes equal the pre-install file; the backup is also still present for you to compare and remove after you confirm. If it was edited after install, your additions (and any BOM) are still present and only the AAM block / rule prefix is gone.

A clean uninstall leaves **zero** AAM-owned state behind: no AAM rule, no skill, no settings, no environment changes, no scheduled jobs (installation never created any). The one deliberate exception: a pre-install `AGENTS.md.before-aam.bak` from the Codex append procedure is **always kept for your review** after uninstalling — including after a verified restore — because the snippets do not auto-delete it; confirm `AGENTS.md` and delete the backup yourself when satisfied. (A failed install before any change may also leave the backup that was created/verified or an unverified partial backup — inspect and remove it manually as section 7 describes.) The host may keep its **own** records outside the project: WorkBuddy keeps workspace/trust/session metadata in `%USERPROFILE%\.workbuddy\workbuddy.db` and `%USERPROFILE%\.workbuddy\projects\…`, and OmicOS keeps workspace-binding, conversation-ownership and trajectory records under `%USERPROFILE%\.omicos\`. These are host-managed, are not AAM files, are not removed by these snippets and should not be hand-edited.

## 6. Upgrading instead of removing · 6. 升级

先保存修改，按当前版本的卸载说明及哈希处理旧副本，核对剩余文件，再按新版本说明安装。不要直接覆盖用户文件。


To move to a newer AAM version: uninstall the old copy as above (verify it is gone), then install the new copy from step 1 of [INSTALL.md](INSTALL.md). Do not overwrite the old files in place — that way you always know exactly which version is installed and can roll back by re-installing the previous files.

## 7. If a step stops partway, and troubleshooting · 7. 中断恢复与排查

每次失败都先检查状态。两个目标仍完整且身份匹配时，解决占用或权限问题后才可重试。规则已恢复或移除时，不要盲目重跑内容编辑脚本。若仅剩 Skill，单独比对哈希后手工移除该文件，目录为空才移除。内容改写或校验失败时保留备份，结合编辑历史人工恢复，避免旧备份覆盖新笔记。无法识别标记、编码异常或哈希不符时不要绕过检查。仍能看到规则时核对会话和全局副本。


**If a step stops partway (no atomicity guarantee):** the pre-checks run before any change, so a failed identity check leaves everything untouched. After they pass, the deletions and writes are separate file operations; each snippet stops on the first failed read/copy/write/delete or failed post-step verification, but changes already completed are not rolled back automatically. A step can leave a partial state (for example the rule file removed but `SKILL.md` still present, or `AGENTS.md` restored/rewritten but `SKILL.md` not yet deleted). **Do not blindly re-run the snippet.** Stop, inspect `AGENTS.md`, `AGENTS.md.before-aam.bak` (if present) and the skill folder, and compare hashes with the table above. Recover by state:

- **Both AAM files are still present and match AAM's hashes:** fix the blocking condition (locked file, permissions), then re-run the snippet; it re-checks before changing anything.
- **`AGENTS.md` was already restored/rewritten (no AAM block remains) but `SKILL.md` is still present:** re-running Case B stops at "AAM block not found". Verify `SKILL.md` matches AAM's SHA-256, then delete only that file and its folder only if it is empty by hand.
- **`AGENTS.md` still contains the AAM block and the backup is present:** compare `AGENTS.md` with the backup; run Case B only if its pre-checks pass, or remove only the AAM block by hand.
- **Files are missing or differ unexpectedly, a write/verification failed, or the backup is uncertain:** stop and restore/merge from your backup and your own edits by hand; never delete a backup you cannot identify.

Your `.before-aam.bak` (when present) is your recovery reference and is **never auto-deleted**; remove it yourself only after confirming the restored/cleaned state.

- **The snippet threw "Pre-check failed: … (hash differs)"** — the file at that path was edited or replaced, so it is not AAM's copy. **Nothing was deleted or modified.** Compare it with the expected hash; if it is AAM's text plus your own edits, remove only the AAM text (the rule text, the `SKILL.md` content, or the marked block) by hand and keep your edits.
- **The snippet threw "the AAM block body in AGENTS.md was modified"** — something between the BEGIN/END markers is no longer exactly AAM's rule text (you edited inside the block, or another tool changed it). **Nothing was deleted or modified**, and the backup was not restored or removed. Inspect the block and remove only the lines you intend to by hand; when unsure, keep everything (including the backup).
- **The snippet threw "not valid UTF-8 (it may be UTF-16)"** — `AGENTS.md` is not UTF-8, so the snippet refuses to rewrite it and changes nothing. Convert it to UTF-8 (a BOM is fine) and re-run, or remove the AAM block by hand.
- **The skill folder still exists after uninstalling** — it still contains files that are not AAM's (your own or another tool's). Only AAM's `SKILL.md` was removed. Review the remaining files yourself; never delete the folder recursively as a shortcut.
- **`AGENTS.md` was not restored from the backup** — it was edited after installing (it no longer equals "backup + AAM block"), or the backup could not be confirmed. Only the marked block (or created-rule prefix) was removed; your changes were kept and the backup was left in place for you to inspect. Even after a verified restore, the backup is intentionally kept — delete it yourself after confirming.
- **A `AGENTS.md.before-aam.bak` file is still there after uninstalling** — expected: the snippets always keep the backup after a Codex append uninstall (verified restore, edited file, or unconfirmed backup). Diff it against your `AGENTS.md`, then delete it yourself when satisfied. If the file is not equal to your original `AGENTS.md` bytes (for example a failed or unverified backup copy from a stopped install), inspect it before removing it manually.
- **Installing stopped with "Backup already exists"** — an `AGENTS.md.before-aam.bak` was already there, either from an earlier/partial install or from you. Nothing was written. Inspect the backup and `AGENTS.md` first: if `AGENTS.md` is unchanged since that backup, the Case B procedure above restores `AGENTS.md` (and keeps the backup); inspect and remove the backup manually once satisfied, then install again. Never overwrite or delete a backup you did not expect.
- **Installing stopped with "Backup copy failed" or "Backup verification failed"** — creating or reading back the backup failed, so the snippet did **not** append to `AGENTS.md` and did not copy the skill. `AGENTS.md` is unchanged. Inspect the directory and any leftover `AGENTS.md.before-aam.bak`: do not treat an unverified/partial backup as a valid backup — inspect and remove it manually, fix the cause (permissions, lock, disk), then retry the install.
- **Restore, rewrite or verification failed after the pre-checks passed** — for example a read-only/locked `AGENTS.md`, a write error, or the post-write check found different bytes. The snippet stopped before deleting `SKILL.md`; any backup was kept. Inspect `AGENTS.md` against the backup (if present) and your own edits, restore/merge by hand, verify `SKILL.md` against AAM's hash if it remains, and remove only AAM-owned files you have verified. Do not blindly re-run the snippet.
- **Installing stopped with "already present" / "already installed"** — an identical copy (matching hash) is already installed; nothing needs to be done. If the hash differs, it is a conflict: inspect both files and merge or choose another path yourself.
- **Installing stopped with "UTF-16" / "not valid UTF-8"** — the existing `AGENTS.md` is not UTF-8, so nothing was appended. Convert it to UTF-8 (a BOM is fine) or add the marked block by hand.
- **Rule still appears in a new session** — the host may read another copy (for example a user-scope install you forgot, a project `AGENTS.md` elsewhere in the chain, or Codex's `AGENTS.override.md`). Search for `Agent 资产规则` in your rule files.
- **Skill still listed** — OmicOS needs **Rescan workspace**; WorkBuddy/Codex need a new session; check the skill is not in a second scope or root. The list alone shows discovery, not which copy a session loaded; if the name remains, use the reported source path or session metadata where available, otherwise record it as not observable.
- **`AGENTS.md` block not found** — you may have removed or altered the markers; search the file for `AAM v0.2.3-T3` and delete that section manually, or diff against your backup.
- **Removing files failed with access denied** — do not change ACLs or take ownership as a workaround; close the host or ask your administrator. The leftover text alone does not delete or modify anything.
