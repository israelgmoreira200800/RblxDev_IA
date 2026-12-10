$ErrorActionPreference = 'Stop'
$target = 'C:\Users\israe\OneDrive\Documentos\ClaudeBoss'
if (-not (Test-Path -LiteralPath $target -PathType Container)) {
    throw "Destination folder not found: $target"
}
if (@(Get-ChildItem -LiteralPath $target -Force).Count -gt 0) {
    throw "Destination is not empty; review its contents before installing: $target"
}
foreach ($item in Get-ChildItem -LiteralPath $PSScriptRoot -Force) {
    Copy-Item -LiteralPath $item.FullName -Destination (Join-Path $target $item.Name) -Recurse
}
$sourceFiles = @(Get-ChildItem -LiteralPath $PSScriptRoot -File -Recurse -Force).Count
$targetFiles = @(Get-ChildItem -LiteralPath $target -File -Recurse -Force).Count
if ($sourceFiles -ne $targetFiles) {
    throw "File count mismatch: source=$sourceFiles destination=$targetFiles"
}
Write-Output "ClaudeBoss ready: $target ($targetFiles files)"
