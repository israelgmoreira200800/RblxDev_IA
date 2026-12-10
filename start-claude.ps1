$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
if (-not (Get-Command claude -ErrorAction SilentlyContinue)) {
    throw 'Claude Code was not found in PATH.'
}
& claude
