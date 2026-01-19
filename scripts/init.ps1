# QuickServeCLI Init Script for PowerShell

$ErrorActionPreference = "Stop"
$RepoDir = Resolve-Path "$PSScriptRoot\.."
$VenvDir = Join-Path $RepoDir ".venv"

Write-Host "⚡ Initializing QuickServeCLI..." -ForegroundColor Cyan

# 1. Create venv
if (-not (Test-Path $VenvDir)) {
    Write-Host "   Creating virtual environment..."
    python -m venv $VenvDir
}

# 2. Install dependencies
Write-Host "   Installing dependencies..."
& "$VenvDir\Scripts\python.exe" -m pip install -r "$RepoDir\requirements.txt" | Out-Null

# 3. Add Alias to Profile
$ProfileDir = Split-Path $PROFILE -Parent
if (-not (Test-Path $ProfileDir)) {
    New-Item -Path $ProfileDir -ItemType Directory | Out-Null
}

if (-not (Test-Path $PROFILE)) {
    New-Item -Path $PROFILE -ItemType File | Out-Null
}

$FunctionDef = "
function qserve {
    & `"$VenvDir\Scripts\python.exe`" -m qserve `$args
}
"

$CurrentProfile = Get-Content $PROFILE -Raw -ErrorAction SilentlyContinue
if ($CurrentProfile -notmatch "function qserve") {
    Add-Content -Path $PROFILE -Value "`n# QuickServeCLI`n$FunctionDef"
    Write-Host "   Function 'qserve' added to $PROFILE"
    Write-Host "   Please restart your PowerShell session."
} else {
    Write-Host "   Function 'qserve' already exists in profile."
}

Write-Host "✔  Setup complete!" -ForegroundColor Green
