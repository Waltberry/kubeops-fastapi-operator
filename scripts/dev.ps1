Write-Host "PWD:" (Get-Location)

# Create venv
if (!(Test-Path .venv)) { python -m venv .venv }
.\.venv\Scripts\Activate.ps1

pip install -r operator\requirements.txt
pip install -r app\requirements.txt

Write-Host "Now run operator from operator/ directory:"
Write-Host "  cd operator"
Write-Host "  kopf run --standalone operator.py"
