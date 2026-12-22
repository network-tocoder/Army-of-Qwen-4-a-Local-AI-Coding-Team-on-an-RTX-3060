param([string]$Worker, [string]$TaskFile)
New-Item -ItemType Directory -Force logs | Out-Null
$msg = "Read $TaskFile and do exactly that task. Follow AGENTS.md and CONTRACT.md."
Start-Process cmd -ArgumentList "/c opencode run -m local/qwen4 `"$msg`" < NUL > logs\$Worker.log 2>&1" -WindowStyle Hidden
