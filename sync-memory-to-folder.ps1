param(
    [string] $Target = 'C:\Users\israe\OneDrive\Documentos\ClaudeBoss'
)

$ErrorActionPreference = 'Stop'
$source = (Resolve-Path -LiteralPath $PSScriptRoot).Path.TrimEnd('\')
$targetPath = [System.IO.Path]::GetFullPath($Target).TrimEnd('\')
if ($source -eq $targetPath -or $targetPath.StartsWith($source + '\', [StringComparison]::OrdinalIgnoreCase) -or $source.StartsWith($targetPath + '\', [StringComparison]::OrdinalIgnoreCase)) {
    throw 'Source and destination must be separate folders.'
}
if (-not (Test-Path -LiteralPath (Join-Path $targetPath '.claude\skills'))) {
    throw "ClaudeBoss destination not found: $targetPath. Restore the full workspace first."
}
$relativePaths = @(
    'AI_INSTRUCTIONS.md', 'AGENTS.md', 'GEMINI.md', 'CLAUDE.md', 'START_HERE.md',
    '.claude\agents\action-director.md',
    '.claude\skills\roblox-premium-action-production\SKILL.md',
    '.claude\skills\roblox-visual-memory\SKILL.md',
    'scripts\visual-memory.py', 'memory\README.md', 'memory\lessons.jsonl'
)
$existingMemory = Join-Path $targetPath 'memory\lessons.jsonl'
if (Test-Path -LiteralPath $existingMemory) {
    throw "Memory already exists at $existingMemory. Merge lessons manually to preserve new feedback."
}
foreach ($relative in $relativePaths) {
    if (-not (Test-Path -LiteralPath (Join-Path $source $relative) -PathType Leaf)) {
        throw "Source file missing: $relative"
    }
}
$backup = Join-Path $targetPath ('.memory-update-backup\' + (Get-Date -Format 'yyyyMMdd-HHmmss'))
foreach ($relative in $relativePaths) {
    $from = Join-Path $source $relative
    $to = Join-Path $targetPath $relative
    if (Test-Path -LiteralPath $to) {
        $saved = Join-Path $backup $relative
        New-Item -ItemType Directory -Path (Split-Path -Parent $saved) -Force | Out-Null
        Copy-Item -LiteralPath $to -Destination $saved -ErrorAction Stop
    }
    New-Item -ItemType Directory -Path (Split-Path -Parent $to) -Force | Out-Null
    Copy-Item -LiteralPath $from -Destination $to -Force -ErrorAction Stop
}
Write-Output "Visual memory installed at $targetPath. Existing files backed up at $backup."
