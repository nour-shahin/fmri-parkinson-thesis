<#
Full run of fMRIPrep (stage 3D) for one dataset, one subject at a time.
- Resumable: a subject that finished successfully gets a marker file and is skipped next time.
- Subjects are interleaved (control, patient, control, ...) so a partial run is not biased.
- Deletes each subject's temporary work folder afterwards (with Docker, because of symbolic links).
- Stops before a subject if free disk space is below -MinFreeGB.
- Same fMRIPrep version and options as the pilot (scripts\32_pilot_fmriprep.ps1).
- Writes one line per subject to run_log-<dataset>.txt in the output root.

Run from the project folder in a plain PowerShell window:

  powershell -ExecutionPolicy Bypass -File scripts\35_run_fmriprep_all.ps1 -Dataset neurocon
  powershell -ExecutionPolicy Bypass -File scripts\35_run_fmriprep_all.ps1 -Dataset taowu -OutRoot E:\thesis-derivatives

To pause safely: create the file data\STOP from a second window (New-Item data\STOP). The script
stops after the subject that is running. Delete data\STOP (Remove-Item data\STOP) before starting again.
Finished subjects are always skipped; an interrupted subject is redone. Do not delete data\work by hand.
Use -Max 2 to test the script on two subjects first.
#>
param(
    [Parameter(Mandatory = $true)][ValidateSet("neurocon", "taowu")][string]$Dataset,
    [string]$OutRoot = "data\derivatives",
    [string]$Version = "25.2.5",
    [int]$MinFreeGB = 15,
    [int]$Max = 0
)

$ErrorActionPreference = "Stop"
$proj = (Get-Location).Path
$bidsMap = @{ neurocon = "data\raw\neurocon\neurocon"; taowu = "data\raw\taowu\taowu" }
$bids = (Resolve-Path $bidsMap[$Dataset]).Path
$license = Join-Path $proj "license.txt"
$tflow = Join-Path $proj "data\templateflow"
$workRoot = Join-Path $proj "data\work"
$image = "nipreps/fmriprep:$Version"

if ([IO.Path]::IsPathRooted($OutRoot)) { $rootFull = $OutRoot } else { $rootFull = Join-Path $proj $OutRoot }
$out = Join-Path $rootFull "fmriprep-$Dataset"
$log = Join-Path $rootFull "run_log-$Dataset.txt"

if (-not (Test-Path $license)) { throw "license.txt not found in the project folder" }
if (-not (Test-Path (Join-Path $bids "dataset_description.json"))) { throw "dataset_description.json missing in $bids" }
New-Item -ItemType Directory -Force $out, $workRoot, $tflow | Out-Null

function FreeGB($path) {
    $drive = New-Object IO.DriveInfo ((Split-Path $path -Qualifier))
    return [math]::Round($drive.AvailableFreeSpace / 1GB, 1)
}

# subject order: interleave controls and the others
$all = @(Get-ChildItem $bids -Directory -Filter "sub-*" | ForEach-Object { $_.Name.Substring(4) } | Sort-Object)
$ctrl = @($all | Where-Object { $_ -like "control*" })
$oth = @($all | Where-Object { $_ -notlike "control*" })
$order = @()
for ($i = 0; $i -lt [Math]::Max($ctrl.Count, $oth.Count); $i++) {
    if ($i -lt $ctrl.Count) { $order += $ctrl[$i] }
    if ($i -lt $oth.Count) { $order += $oth[$i] }
}

$doneNow = 0
$failed = @()
$skipped = 0
$runStart = Get-Date
Write-Host "Dataset $Dataset : $($order.Count) subjects, output $out, fMRIPrep $Version"

foreach ($s in $order) {
    if ($Max -gt 0 -and $doneNow -ge $Max) { break }
    $marker = Join-Path $out ".done-$s"
    if (Test-Path $marker) { $skipped++; continue }

    # graceful pause: create the file data\STOP (for example: New-Item data\STOP) and the script
    # stops after the subject that is running now. Delete data\STOP before the next start.
    if (Test-Path (Join-Path $proj "data\STOP")) {
        $msg = "{0} | PAUSED by data\STOP before sub-{1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm"), $s
        Add-Content $log $msg; Write-Host $msg
        break
    }

    $freeOut = FreeGB $out
    $freeWork = FreeGB $workRoot
    if ($freeOut -lt $MinFreeGB -or $freeWork -lt $MinFreeGB) {
        $msg = "{0} | STOP before sub-{1}: free disk output {2} GB, work {3} GB (limit {4} GB)" -f (Get-Date -Format "yyyy-MM-dd HH:mm"), $s, $freeOut, $freeWork, $MinFreeGB
        Add-Content $log $msg; Write-Host $msg
        break
    }

    $work = Join-Path $workRoot "$Dataset-$s"
    New-Item -ItemType Directory -Force $work | Out-Null
    $dockerArgs = @(
        "run", "--rm",
        "-v", "${bids}:/data:ro",
        "-v", "${out}:/out",
        "-v", "${work}:/work",
        "-v", "${tflow}:/home/fmriprep/.cache/templateflow",
        "-v", "${license}:/opt/freesurfer/license.txt:ro",
        $image,
        "/data", "/out", "participant",
        "--participant-label", $s,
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
    $code = $LASTEXITCODE
    $sw.Stop()

    if ($code -eq 0) { New-Item -ItemType File -Force $marker | Out-Null } else { $failed += $s }

    # remove the temporary work folder from inside Linux (symbolic links)
    docker run --rm --entrypoint rm -v "${workRoot}:/work" $image -rf "/work/$Dataset-$s" | Out-Null

    $line = "{0} | sub-{1} | fMRIPrep {2} | exit {3} | time {4:hh\:mm\:ss} | free disk output {5} GB" -f `
        $start.ToString("yyyy-MM-dd HH:mm"), $s, $Version, $code, $sw.Elapsed, (FreeGB $out)
    Add-Content $log $line
    Write-Host $line
    $doneNow++
}

$summary = "Finished at {0}. Processed now: {1}; already done and skipped: {2}; failed: {3} {4}" -f `
    (Get-Date -Format "yyyy-MM-dd HH:mm"), $doneNow, $skipped, $failed.Count, ($failed -join ", ")
Add-Content $log $summary
Write-Host $summary
