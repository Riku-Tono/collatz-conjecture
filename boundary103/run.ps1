param([ValidateRange(4614,1000000000)][int]$Limit=10000000)
$ErrorActionPreference = 'Stop'
if (-not ('Collatz103' -as [type])) {
    Add-Type -Path (Join-Path $PSScriptRoot 'Collatz103.cs') -CompilerOptions '/optimize'
}
[Collatz103]::Run($Limit)
