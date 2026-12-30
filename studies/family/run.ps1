param([int]$Top=2187,[long]$End=1000000000,[string]$OutFile='family.csv',[int]$Workers=4)
$ErrorActionPreference='Stop'
if (-not ('FamilyCount' -as [type])) {
    Add-Type -Path (Join-Path $PSScriptRoot 'FamilyCount.cs') -CompilerOptions '/optimize'
}
[FamilyCount]::Run($Top,$End,(Join-Path $PSScriptRoot $OutFile),$Workers)
