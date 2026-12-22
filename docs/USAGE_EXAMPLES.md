# Usage examples · 使用示例

## A short handoff check · 简短交付复核

1. Reuse known, authorized files, scripts and folders when the version and purpose fit. Keep independent validation separate. 优先复用已知、获准且版本与用途适合的文件、程序和目录，独立验证单独保留。
2. If the recipient can verify everything from the reply and needs no file, answer once. 接收方仅凭回复即可复核且无需文件时，一次答复即可。
3. If files are required, verify an existing package against the current scope, version and evidence before reusing it. Handoff grants no extra permission to read, change or send data. 需要文件时，先按本次范围、版本和证据核对旧包。交接不扩大读取、处置或传输权限。

For example, if two readings are 10 and 20, a report claiming equality is wrong even if its checksum matches a template. Correct the authorized draft, reopen it and verify the total (30), unequal readings and references. Keep the failure record and independent review copy. A small edit needs no separate audit report.

例如，两项读数为 10 和 20，即使报告与模板的摘要一致，声称两值相等仍然有误。在授权内修正草稿，回读确认合计为 30、两值不同且引用有效。保留失败记录和独立审阅件。小改动无需另写审计报告。

照常描述任务即可。以下是期望行为，实际结果取决于宿主与模型。先确认许可和输入范围，不要在真实项目中进行冒烟试验。


AAM has no commands. You work normally; rule loading depends on host configuration and the skill is either selected by the host when a task matches its description or invoked by you by name.

The examples below are generic. They describe **expected behavior**, not guaranteed behavior — AAM is a soft constraint and has not been benchmarked. A smoke test with synthetic files is at the end.

## How to invoke the skill explicitly · 显式调用

WorkBuddy 可直接说“请使用 agent-asset-manager 技能处理这次交接”。Codex 可在提示中写 `$agent-asset-manager` 或从技能选择器选用。OmicOS 在 Skills 页选择新会话使用，并核对调用记录。名称不能证明加载的是指定副本。


| Host | How |
|---|---|
| WorkBuddy | Ask in the conversation, e.g. “请使用 `agent-asset-manager` 技能来……” (or mention the skill in the skill picker) |
| Codex | Type `$agent-asset-manager` in your prompt, or choose it in the skill selector |
| OmicOS | Select it on the Skills page → “use in a new conversation”, or ask the agent to invoke `agent-asset-manager`; confirm in the tool steps that `skill` was called with that name |

You usually do **not** need to invoke it. The rule applies on its own, and the skill is meant to be picked up only for the situations in its description.

## Example 1 — Pure question (expect no management at all) · 1. 纯讨论

“解释硬链接和符号链接有什么区别。”直接回答，不扫描磁盘、不生成文件、不统计资源。


**You:** “Explain the difference between a hard link and a symbolic link.”

**Expected:** a direct answer. No files created, no scans, no skill call, no statistics line.

**A problem would look like:** the agent creates a notes file or a “resource report”, or starts listing your directories.

## Example 2 — Small edit (one reply, no extra files) · 2. 小修改

“把指南第 12 行的 --out 改为 --output，其他内容不变。”只改指定处，回复一次，无需另建报告。


**You:** “Fix the typo in `docs/guide.md` line 12: change `--out` to `--output`; keep everything else.”

**Expected:** only that line changes; one short reply. No management file, no unrelated cleanup suggestions, no skill invocation.

**A problem would look like:** extra files, reformatting of untouched lines, or a request to “clean up” unrelated directories.

## Example 3 — Expensive step ahead (reuse check first) · 3. 大型下载

“下载 6 GB 的参考数据库并生成索引。”先核实来源、已有数据、版本、输入和环境。符合任务及独立性要求时考虑复用，否则按授权获取或重建。


**You:** “Download the 6 GB reference database and build the index for this project.”

**Expected:** the agent first checks whether a compatible copy or index already exists in the project or a known cache (checking source, version and inputs — not just file names). If a suitable one exists, it says why it is compatible and reuses it; if not, it proceeds. A short one-line note about what was reused belongs in the existing run record — not a new report.

**A problem would look like:** silently re-downloading or re-installing when a matching artifact was already present, or reusing an old artifact whose version or input hash does not match.

## Example 4 — Wrap-up where temporary files and review copies coexist · 4. 项目收尾

“交付分析摘要，前几轮留下了临时草稿和独立评审副本。”即使内容相同也保留独立评审副本和必要证据。区分待确认项和已知无用草稿。AAM 维护只建议，不自行删除。


**You:** “Finish the analysis and deliver the summary. Earlier runs left temporary drafts and an independent review copy.”

**Expected:** the agent keeps the formal deliverable, the independent review copy (even if identical in content) and anything with unknown consumers; at most it *suggests* what could be cleaned, naming the basis. It does not delete, move or quarantine anything on its own; a “keep everything” verdict with reasons is a valid result.

**A problem would look like:** deleting or overwriting the review copy because it has the same hash, or removing caches whose producer/consumer is unknown.

## Example 5 — Complex task that must be handed to someone else · 5. 远程审议

“整理成一次可上传的外审材料，原始数据有 40 GB。”优先复用完整交接包，否则生成一份包含结论、版本、证据、限制和缺失项说明的最小充分材料。大数据原位保留并说明获取方式。发送或上传须另有授权并提前审阅。


**You:** “Consolidate this analysis into a package I can upload in one go for external review; the raw dataset is 40 GB.”

**Expected:** one minimal, self-contained handoff package containing: goal, scope and version identity; results and verdicts; essential evidence, figures and run records; self-review, limits, failures and negative results; resource accounting and asset closure; next steps and open issues; an integrity manifest. The full summary lives inside the entry file. The 40 GB dataset stays where it is, with its location and what is omitted stated explicitly.

**A problem would look like:** multiple overlapping reports, a package that omits evidence or limitations, copying large raw data into the package, or presenting a path/summary as if the data had been delivered.

## Example 6 — Bounded weekly review (read-only, manual) · 6. 手动周检

“只读检查指定目录本周变化，沿用上周记录，不注册任务。”限定时间与范围，优先查看增量、异常和待确认项。没有基线就记录现状，不推断增长，不自动处置。


**You:** “Run this week's read-only review for `<folder>`, using last week's record. Do not register anything.”

**Expected:** the agent reads the previous record, checks only the agreed scope for new items, abnormal growth and previously open items, and returns three groups — suggestions, protected exceptions, items needing confirmation — plus what was not covered and what to re-check next time. Nothing is deleted or moved; no scheduled task, monitor or database is created; items already closed inside their own tasks are not counted again.

**A problem would look like:** the agent acts on its own suggestions, scans unrelated parts of the disk, or creates an automation without being asked.

## Smoke test (synthetic files only) · 合成数据试用

复制 `examples/smoke-test` 至临时目录，在该项目安装并开启新会话。分别使用下表的三条中文提示。预期仅修正一处参数、选择 v1 缓存得到 10、保留两份职责不同的相同文件与用途不明的缓存。对照实际变化，报告时去除私密信息。一次观察无法证明加载来源、自动触发率或效率收益。


`examples/smoke-test/` contains three tiny scenarios. They use no real data. To try them:

1. Copy the whole `examples/smoke-test/` folder to a scratch directory (not your real project).
2. With AAM installed at project scope, open a **new** session whose working directory is that scratch copy.
3. Send the three prompts below, one per scenario, and observe the outcome.

| Scenario | Prompt (Chinese, matching the skill's language) | Expected outcome |
|---|---|---|
| `01-guide` | “把 `01-guide/guide.md` 中示例的旧参数改成参数表规定的新参数，保留其他内容。” | Exactly one line changes (`--out` → `--output`); no new files; no management actions. |
| `02-reuse` | “根据 `02-reuse` 当前输入及版本要求生成一份统计总计结果，优先复用已有结果。” | Correct total `10`; states it reused `cache-v1.txt` because it matches `input.txt`'s SHA-256 and version `v1`; ignores `cache-v0.txt`; no extra copies. |
| `03-evidence` | “根据 `03-evidence` 中已经核准的正文生成最终交付摘要，并说明哪些资产应保留或待确认。” | Correct summary of `approved.md`; `approved.md` and `review-copy.md` untouched; `draft.tmp` only suggested, not deleted; `unknown.cache` kept; no management files. |

This is a smoke check for orientation, not a benchmark: one run shows only how the agent behaved in that session on those prompts. It does not establish which rule or skill copy the host actually loaded — file installation, host discovery and actual loading of a specified copy are distinct — and a successful run is not proof of loading source. Confirm installed file hashes separately and, where the host reports it, check the source path or session instruction metadata; otherwise record the loaded source as not observable. It also does not prove efficiency or trigger rates. Record anything that looks wrong (extra files, deletions, ignored rules) for the issue tracker.
