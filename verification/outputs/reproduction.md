# Native reproduction

OMP v19.4.1 on native Windows. Integrated repo, not sibling worktrees. No global installation, `--profile`, auth setup, credential export/copy or persistent settings write.

## Disposable overlay

`native-overlay.yml` records the tested overlay. `skills.customDirectories` points to the repo parent of `ana-seo`, not the skill file. Other installed specialist roots remain external and readable.

```powershell
$repo = 'C:/Users/ahmad/orca/workspaces/master-seo-stack'
$overlay = "$repo/verification/outputs/native-overlay.yml"
omp config get skills.customDirectories --config $overlay --json
omp --config $overlay --cwd $repo --model 9router/cx/gpt-6.1-sol --thinking high --no-prewalk --no-session --no-tools --tools read --offline --no-lsp --no-extensions --no-rules --no-context-files --no-title --mode json --max-time 240 -p '<prompt from the corresponding receipt argv final element>'
```

Exact actual argv, prompt, exit status, duration, observed provider/model, native skill expansion and tool calls are preserved in each `*.receipt.json`. Matching `*.md` is the actual final model answer, not an expected answer. Seven independent invocations: discovery, explicit, technical, content-geo, maps-backlinks, missing-hostile, resume. `--no-tools --tools read` exposes only built-in read and loads no MCP/LSP/extensions/custom tools/memory. `read` itself can fetch URLs, so local-only prompt restrictions and inspected action paths remain necessary. `--offline` is not a network firewall. The required model call is authorized; no auxiliary provider call was observed.

## Loader evidence

Discovery prompt deliberately does not name `ana-seo`, attach its body or point to its path. The model chose it from discovered descriptions and called `read` on `skill://ana-seo`; the read receipt records the integrated package path.

Explicit invocation begins `/skill:ana-seo`. Before assistant actions, OMP emitted `role: custom`, `customType: skill-prompt` and `[IMPORTANT: User invoked the "ana-seo" skill; follow its instructions. Full skill below.]`. The expanded content starts with the exact shipped body after YAML frontmatter removal, recorded by SHA-256 and boolean comparison. This is native loader expansion, not `@file` attachment or `--append-system-prompt`. The model's prose saying it did not invoke a native loader is not used as loader evidence; the CLI event proves expansion independently. It subsequently read on-disk SKILL.md and routing.

## Evidence retention

Only final answers, concise call/outcome receipts, model/effort dispatch evidence, local check results and reviewed hashes are retained here. Raw events, dependency bodies and private thinking are not shipped. The temporary launch/compaction/local-check scripts are ignored scratch, not a custom evaluation platform. No sandbox Python suite or unrelated source tests were run.
