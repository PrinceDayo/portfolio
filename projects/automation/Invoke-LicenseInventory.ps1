# Azure Automation PowerShell runbook; requires an approved managed identity and Graph read permission.
$ErrorActionPreference = "Stop"
Disable-AzContextAutosave -Scope Process | Out-Null
Connect-AzAccount -Identity | Out-Null
$token = (Get-AzAccessToken -ResourceUrl "https://graph.microsoft.com").Token
if ($token -isnot [securestring]) { $token = ConvertTo-SecureString $token -AsPlainText -Force }
$uri = 'https://graph.microsoft.com/v1.0/subscribedSkus?$select=skuPartNumber,consumedUnits,prepaidUnits'
do {
  if (([uri]$uri).Host -ne 'graph.microsoft.com' -or ([uri]$uri).Scheme -ne 'https') { throw 'Unexpected Graph host' }
  $page = Invoke-RestMethod -Uri $uri -Authentication Bearer -Token $token
  $page.value | ForEach-Object { [pscustomobject]@{ SKU=$_.skuPartNumber; Used=$_.consumedUnits; Enabled=$_.prepaidUnits.enabled } }
  $uri = $page.'@odata.nextLink'
} while ($uri)
