param([string]$OutputDirectory = "reports")
$ErrorActionPreference = "Stop"
$runner = Join-Path $PSScriptRoot "run_all.py"
& python $runner --test --output $OutputDirectory
if ($LASTEXITCODE -ne 0) { throw "Portfolio validation failed" }
Import-Csv (Join-Path $OutputDirectory "findings.csv") | Group-Object project | Select-Object Name, Count
