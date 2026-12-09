# Demonstration only: reads a local synthetic CSV; no service connection.
param([Parameter(Mandatory)][string]$Path,[datetimeoffset]$AsOf = [datetimeoffset]::UtcNow)
$ErrorActionPreference = 'Stop'
Import-Csv -LiteralPath $Path | ForEach-Object {
    $due = [datetimeoffset]::Parse($_.DueUtc, [cultureinfo]::InvariantCulture)
    [pscustomobject]@{
        TicketId = $_.TicketId
        Status = $_.Status
        Overdue = ($_.Status -ne 'Closed' -and $due -lt $AsOf)
    }
}
