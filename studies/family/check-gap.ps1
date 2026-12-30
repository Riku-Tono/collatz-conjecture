$ErrorActionPreference='Stop'
if (-not ('NoGap' -as [type])) {
    Add-Type -Path (Join-Path $PSScriptRoot 'NoGap.cs') -CompilerOptions '/optimize'
}
[NoGap]::Run(2187,10000000000,2)
