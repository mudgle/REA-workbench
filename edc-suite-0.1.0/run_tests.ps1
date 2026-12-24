# Runs the test suites. They need a private corpus in ../originals (see tests/README.md).
$ErrorActionPreference = "Continue"
$node = (Get-Command node -ErrorAction SilentlyContinue)
$py = (Get-Command python -ErrorAction SilentlyContinue)
if (-not $node) { Write-Host "node not found - skipping JS tests"; exit 1 }
$fail = 0
foreach ($t in @("tests/suite_test.js","tests/cli_test.js","tests/web_test.js")) {
  if (Test-Path $t) { & $node $t; if ($LASTEXITCODE -ne 0) { $fail++ } }
}
if ($py -and (Test-Path "tests/selftest.py")) { & $py "tests/selftest.py"; if ($LASTEXITCODE -ne 0) { $fail++ } }
if ($fail) { Write-Host "$fail suite(s) failed"; exit 1 }
Write-Host "all suites passed"
