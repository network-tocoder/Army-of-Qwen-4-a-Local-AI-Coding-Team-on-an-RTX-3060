# Rules for every worker agent (OpenCode + local Qwen)

- Work ONLY inside this project folder. Never touch files outside it.
- Only edit the files your role owns (see CONTRACT.md). Read anything else, but do not change it.
- Never edit: CONTRACT.md, PROJECT_BRIEF.md, AGENTS.md, ORCHESTRATOR_RULES.md, samples/, judge/, logs/.
- Never delete files. If something must go, write it in NOTES.md and the orchestrator decides.
- Follow CONTRACT.md exactly: same function names, same keys, same types.
- Keep changes small. Finish the one task you were given, run its check command, then stop.
- If you are blocked or the contract seems wrong, write the reason in NOTES.md and stop.
- Do not re-read the whole project. Open only the files named in your task.

## Roles
- Parser: src/parsers/ (text PDFs, OCR for scanned PDFs and photos)
- Exporter: src/categorize.py, src/export/
- App: src/cli.py, src/app.py
- QA: tests/ (pytest), runs `python judge/score.py` and reports failures in NOTES.md
