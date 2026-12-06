param(
 [string]$Location = 'eastus2',
 [string]$VmSize = 'Standard_D8as_v5'
)
$ErrorActionPreference = 'Stop'
if (-not (Get-Command az -ErrorAction SilentlyContinue)) { throw 'Install Azure CLI first.' }
az account show --query "{name:name,state:state,subscription:id}" -o table
if ($LASTEXITCODE -ne 0) { throw 'Sign in and select an authorized Azure subscription.' }
az vm list-skus --location $Location --size $VmSize --all --query "[?name=='$VmSize'].{name:name,restrictions:restrictions}" -o json
if ($LASTEXITCODE -ne 0) { throw 'SKU query failed.' }
az vm list-usage --location $Location -o table
if ($LASTEXITCODE -ne 0) { throw 'Quota query failed.' }
Write-Host 'READ ONLY: no resources created.'
Write-Host 'Manually verify remaining credits, expiry, enabled spending limit and total estimated cost in Azure portal. This script cannot verify billing eligibility or guarantee zero charges.'
