<#
.SYNOPSIS
Summarizes a synthetic or sanitized CSV device inventory locally.
.NOTES
Demonstration script; not tested in production. No network calls or changes.
#>
param([Parameter(Mandatory)][string]$Path)
$ErrorActionPreference = 'Stop'
$rows = @(Import-Csv -LiteralPath $Path)
if ($rows.Count -eq 0) { throw 'Inventory is empty.' }
if ('Status' -notin $rows[0].PSObject.Properties.Name) { throw 'Missing Status column.' }
$rows | Group-Object Status | Select-Object Name, Count
