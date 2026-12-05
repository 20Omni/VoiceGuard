$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

$start = Get-Date

Write-Host "=== VOICEGUARD EXECUTION ==="

if (!(Test-Path ".venv\Scripts\python.exe")) {
    Write-Host "Creating virtual environment..."
    python -m venv .venv
}

$Python = ".\.venv\Scripts\python.exe"

Write-Host "`nInstalling pinned dependencies..."
& $Python -m pip install --disable-pip-version-check -r requirements.txt
if ($LASTEXITCODE -ne 0) { throw "Dependency installation failed" }

Write-Host "`n[1/4] Running tests..."
& $Python -m pytest tests -q
if ($LASTEXITCODE -ne 0) { throw "Tests failed" }

Write-Host "`n[2/4] Evaluating sample calls..."
& $Python -m src.evaluate
if ($LASTEXITCODE -ne 0) { throw "Evaluation failed" }

Write-Host "`n[3/4] Running benchmark..."
& $Python -m src.benchmark --calls 10000
if ($LASTEXITCODE -ne 0) { throw "Benchmark failed" }

$elapsed = ((Get-Date) - $start).TotalSeconds
Write-Host "`nEvaluation completed in $([math]::Round($elapsed,2)) seconds."

Write-Host "`n[4/4] Starting VoiceGuard API..."
& $Python -m uvicorn src.main:app --host 127.0.0.1 --port 8001