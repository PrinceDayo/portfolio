# Local synthetic CSV only; columns SKU,Purchased,Assigned
param([Parameter(Mandatory)][string]$Path)
$ErrorActionPreference = 'Stop'
Import-Csv -LiteralPath $Path | ForEach-Object {
 $p = [int]$_.Purchased; $a = [int]$_.Assigned
 if ($p -lt 0 -or $a -lt 0) { throw 'Negative count' }
 [pscustomobject]@{ SKU=$_.SKU; Available=($p-$a); Overallocated=($a -gt $p) }
}
