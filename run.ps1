# LexiChain Run PowerShell Script
# Usage: ./run.ps1 <script_name> [args]

param(
    [Parameter(Mandatory=$true, Position=0)]
    [string]$Script,
    [Parameter(ValueFromRemainingArguments=$true)]
    [string[]]$Arguments
)

if (-not (Test-Path "venv")) {
    Write-Error "Virtual environment 'venv' not found. Please run: python -m venv venv"
    return
}

Write-Host "[INFO] Running $Script via LexiChain Environment..." -ForegroundColor Cyan
& ".\venv\Scripts\python.exe" $Script @Arguments

if ($LASTEXITCODE -ne 0) {
    Write-Host "[ERROR] Script failed with exit code $LASTEXITCODE" -ForegroundColor Red
}
