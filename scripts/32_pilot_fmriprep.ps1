<#
Pilot run of fMRIPrep for ONE subject (stage 3C). Run from the project folder in PowerShell:

  powershell -ExecutionPolicy Bypass -File scripts\32_pilot_fmriprep.ps1 `
      -BidsRoot data\raw\neurocon\neurocon -Subject control032014

Subject is the label WITHOUT the "sub-" prefix.
Writes: data\derivatives\fmriprep-pilot (results), data\work\pilot-<subject> (temporary files),
        data\derivatives\pilot_log.txt (time, exit code, disk use).
All of these are inside data\, which Git ignores.
#>
param(
    [Parameter(Mandatory = $true)][string]$BidsRoot,
    [Parameter(Mandatory = $true)][string]$Subject,
    [string]$Version = "25.2.5"
)

$ErrorActionPreference = "Stop"
$proj    = (Get-Location).Path
$bids    = (Resolve-Path $BidsRoot).Path
$license = Join-Path $proj "license.txt"
$out     = Join-Path $proj "data\derivatives\fmriprep-pilot"
$work    = Join-Path $proj "data\work\pilot-$Subject"
$tflow   = Join-Path $proj "data\templateflow"
$log     = Join-Path $proj "data\derivatives\pilot_log.txt"

if (-not (Test-Path $license)) { throw "license.txt not found in the project folder" }
if (-not (Test-Path (Join-Path $bids "dataset_description.json"))) {
    throw "dataset_description.json missing in $bids (run scripts\31_add_bids_description.py)"
}
if (-not (Test-Path (Join-Path $bids "sub-$Subject"))) { throw "sub-$Subject not found in $bids" }

New-Item -ItemType Directory -Force $out, $work, $tflow | Out-Null

$dockerArgs = @(
    "run", "--rm",
    "-v", "${bids}:/data:ro",
    "-v", "${out}:/out",
    "-v", "${work}:/work",
    "-v", "${tflow}:/home/fmriprep/.cache/templateflow",
    "-v", "${license}:/opt/freesurfer/license.txt:ro",
    "nipreps/fmriprep:$Version",
    "/data", "/out", "participant",
    "--participant-label", $Subject,
    "--fs-no-reconall",
    "--skip-bids-validation",
    "--output-spaces", "MNI152NLin2009cAsym:res-2",
    "--nthreads", "4",
    "--omp-nthreads", "2",
    "--mem-mb", "4500",
    "--low-mem",
    "--stop-on-first-crash",
    "--fs-license-file", "/opt/freesurfer/license.txt",
    "-w", "/work"
)

$start = Get-Date
$sw = [Diagnostics.Stopwatch]::StartNew()
docker @dockerArgs
$exit = $LASTEXITCODE
$sw.Stop()

function SizeGB($p) {
    if (-not (Test-Path $p)) { return 0 }
    $s = (Get-ChildItem $p -Recurse -File -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum
    return [math]::Round($s / 1GB, 2)
}

$line = "{0} | sub-{1} | fMRIPrep {2} | exit {3} | time {4:hh\:mm\:ss} | output {5} GB | work {6} GB" -f `
    $start.ToString("yyyy-MM-dd HH:mm"), $Subject, $Version, $exit, $sw.Elapsed, (SizeGB $out), (SizeGB $work)
Add-Content -Path $log -Value $line
Write-Host $line
