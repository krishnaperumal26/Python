$outDir = Join-Path $PSScriptRoot '..\anaconda-uninstall-backup' | Resolve-Path -Relative
$outDir = Join-Path (Split-Path -Parent $PSScriptRoot) 'anaconda-uninstall-backup'
if(-not (Test-Path $outDir)) { New-Item -Path $outDir -ItemType Directory | Out-Null }
Get-ChildItem Env: | Out-File (Join-Path $outDir 'env_vars.txt') -Encoding utf8
[Environment]::GetEnvironmentVariable('Path','User') | Out-File (Join-Path $outDir 'user_path.txt') -Encoding utf8
[Environment]::GetEnvironmentVariable('Path','Machine') | Out-File (Join-Path $outDir 'machine_path.txt') -Encoding utf8
Write-Host "Backups written to $outDir"

# Check common Anaconda install locations and write results
$locations = @(
    'C:\\ProgramData\\Anaconda3',
    'C:\\ProgramData\\anaconda3',
    "$env:USERPROFILE\\Anaconda3",
    "$env:USERPROFILE\\anaconda3",
    "$env:USERPROFILE\\Miniconda3",
    'C:\\Anaconda3'
)
$report = Join-Path $outDir 'install_locations.txt'
"Checking common Anaconda locations:" | Out-File $report -Encoding utf8
foreach($loc in $locations){
    $exists = Test-Path $loc
    "{0} => {1}" -f $loc, $exists | Out-File $report -Append -Encoding utf8
}

# Check for conda on PATH
$condaCmd = Get-Command conda -ErrorAction SilentlyContinue
if($condaCmd){
    "conda found at: $($condaCmd.Path)" | Out-File $report -Append -Encoding utf8
} else {
    "conda not found on PATH" | Out-File $report -Append -Encoding utf8
}
Write-Host "Location check written to $report"