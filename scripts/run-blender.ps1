param([Parameter(Mandatory=$true)][string]$ScriptPath)
$ErrorActionPreference = 'Stop'
$blenderExe = (Get-Command blender -ErrorAction SilentlyContinue | Select-Object -First 1 -ExpandProperty Source)
if (-not $blenderExe) { throw 'Blender executable not found in PATH.' }
$resolvedScript = (Resolve-Path -LiteralPath $ScriptPath).Path
& $blenderExe --background --python-exit-code 1 --python $resolvedScript
if ($LASTEXITCODE -ne 0) { throw "Blender failed with exit code $LASTEXITCODE. Check executable access and the Blender console output." }
