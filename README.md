# Agent Asset Manager

**V1.0 · Pre-release · v1.0.0 · English / [简体中文](README.zh-CN.md)**

Give your coding agent a way to decide when to reuse a result, what to keep after a failed run, and how much to hand over. AAM consists of two Markdown files. It runs no background jobs.

> **Work First · Less Waste · Clean When Useful · Safety by Default · Invisible Management**

## What changes in a project?

| Situation | What to expect |
| --- | --- |
| A one-line fix | Make the edit and reply once. Skip the asset inventory. |
| An expensive rerun | Check inputs, versions and purpose. Rerun when independent verification matters. |
| A failed test followed by a successful retry | Keep the useful failure record. Identify disposable scratch files separately. |
| A review handoff | Give a local reviewer the path and command. Reuse a complete package when a remote reviewer needs one. |

The **Rule** stays in project instructions where supported. It sets priorities and protects existing work. The **Skill** adds guidance for complicated handoffs, reuse and bounded reviews. Both frozen texts are in Chinese; this English README is a translation of the project overview, not an English Skill implementation. AAM maintenance only recommends actions. A separately authorized task retains its own permissions. Preparing a package never authorizes sending it.

## Try it in a disposable project

Choose one host and one scope. Check for existing copies first. Follow the [installation guide](docs/INSTALL.md) and verify file hashes before starting a fresh session.

| Host | Start here | What to verify |
| --- | --- | --- |
| WorkBuddy | Install §2 · project rule and Skill | Trust prompts and duplicate global copies. The observed session did not independently establish the Skill source. |
| Codex | Install §3 · AGENTS.md and Skill | Back up and append to existing instructions. Never delete your own AGENTS.md. The original D-CX discovery test was not run. |
| OmicOS | Install §4 · workspace Skill | Rescan the workspace. A global Skill with the same name shadowed the workspace copy in the observed session. |

Try the [three synthetic examples](docs/USAGE_EXAMPLES.md). A listed name shows discovery. Use a source path or session metadata to identify the loaded copy. If unavailable, report it as unobservable. Follow [rollback instructions](docs/UNINSTALL.md) for your installation mode.

## Check the delivered result

Start with the current inputs and the recipient’s needs. Before handoff, reopen the saved result, follow its links and compare the key claim with its source. If a write failed, say what remains unsaved.

In a later [candidate trial](COMPATIBILITY.md#candidate-observations), all three final summaries were correct. Codex needed an external file workflow, WorkBuddy used manual reads, and OmicOS loaded the candidate alongside the global rule. No host demonstrated reliable automatic review across tasks. V1 still installs only the two Markdown files.

## Evidence and limits

- Historical F4 file checks passed **11/11** in synthetic projects on one Windows machine (WorkBuddy 4, Codex 5, OmicOS 2). These checks used earlier snippets. WorkBuddy and OmicOS each had one limited discovery session.
- r7 passed **118/118 assertions** in isolated synthetic tests on Windows PowerShell 5.1. Independent review AAM-009 concluded `PASS_SCOPED_WITH_LIMITATIONS`. This release uses the frozen T3 v0.2.3 texts from r7.
- Codex and OmicOS usage feedback both rated AAM **somewhat helpful**. No measured efficiency gain can be attributed to AAM.

AAM guides model behavior. The host and user must enforce permissions. Remote handoff overcollection (P-1) and indirect prompt injection (P-2) are untested. Review contents before sharing. Automatic triggering, cross-platform behavior and extreme I/O failures remain unverified or only partly covered. File changes are non-atomic. Avoid linked paths, junctions and reparse points. Hosts can retain their own records after removal.

[Compatibility](COMPATIBILITY.md) · [Security](SECURITY.md) · [Changes](CHANGELOG.md)

## License

[**AAM Noncommercial and Anthropic Exclusion License 1.0**](LICENSE) · Source-available · No OSI approval

Noncommercial personal, educational and research use is permitted subject to the license. Commercial use requires separate prior written permission. Anthropic and the related parties defined in §4 have **no general license or independent exploitation rights** under this license. Section 4 contains a **narrow, conditional exception for processing initiated by eligible independent users**; this is **not blanket permission** to use Claude, Claude Code, or Anthropic APIs. Users must review applicable provider terms and data controls before submitting AAM content, including any training, safety-review, or retention exceptions. Free redistribution requires the same terms, notices and dated changes. English governs.

**License scope:** This custom license is source-available, not OSI-approved open source. Separate rights under applicable law or platform agreements (including GitHub hosting terms) are not overridden by this license.

Copyright (c) 2026 YangZhen Lu
