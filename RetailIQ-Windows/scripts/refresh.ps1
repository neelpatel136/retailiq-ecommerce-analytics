param([ValidateSet("demo","olist")]$Mode="demo",[switch]$Database)
Set-Location "$PSScriptRoot\.."
$python = ".\.venv\Scripts\python.exe"
& $python -m src.pipeline --mode $Mode
if ($LASTEXITCODE) { throw "Input validation or refresh failed" }
& $python -m src.models $Mode
if ($LASTEXITCODE) { throw "Model refresh failed" }
& $python -m src.report --mode $Mode
if ($LASTEXITCODE) { throw "Report failed" }
if ($Database) {
 & $python -m src.db $Mode
 if ($LASTEXITCODE) { throw "Database failed" }
}
if ($Mode -eq "olist") {
 & $python -m src.powerbi
 if ($LASTEXITCODE) { throw "Power BI export failed" }
 & $python -m src.excel
 if ($LASTEXITCODE) { throw "Excel export failed" }
}
