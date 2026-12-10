param(
    [string] $Target = 'C:\Users\israe\OneDrive\Documentos\ClaudeBoss'
)

$ErrorActionPreference = 'Stop'
$source = (Resolve-Path -LiteralPath $PSScriptRoot).Path.TrimEnd('\')
$targetPath = [System.IO.Path]::GetFullPath($Target).TrimEnd('\')
if ($targetPath -eq $source -or $targetPath.StartsWith($source + '\', [StringComparison]::OrdinalIgnoreCase) -or $source.StartsWith($targetPath + '\', [StringComparison]::OrdinalIgnoreCase)) {
    throw 'Source and destination must be separate folders.'
}
if (Test-Path -LiteralPath $targetPath) {
    if (@(Get-ChildItem -LiteralPath $targetPath -Force -ErrorAction Stop).Count -ne 0) {
        throw "Destination is not empty: $targetPath"
    }
} else {
    New-Item -ItemType Directory -Path $targetPath -Force | Out-Null
}

Get-ChildItem -LiteralPath $source -Force |
    Where-Object Name -ne '.git' |
    Copy-Item -Destination $targetPath -Recurse -Force -ErrorAction Stop

$skillCount = @(Get-ChildItem -LiteralPath (Join-Path $targetPath '.claude\skills') -Filter SKILL.md -Recurse).Count
$agentCount = @(Get-ChildItem -LiteralPath (Join-Path $targetPath '.claude\agents') -Filter '*.md').Count
if ($skillCount -ne 62 -or $agentCount -ne 29) {
    throw "Restore needs inspection: $skillCount skills, $agentCount agents at $targetPath"
}
Write-Output "ClaudeBoss restored to $targetPath ($skillCount skills, $agentCount agents)."
