targetScope = 'resourceGroup'
param location string = resourceGroup().location
param networkName string = 'portfolio-lab-vnet'
resource vnet 'Microsoft.Network/virtualNetworks@2023-09-01' = {
 name: networkName
 location: location
 properties: {
  addressSpace: { addressPrefixes: ['10.42.0.0/16'] }
  subnets: [{ name: 'lab', properties: { addressPrefix: '10.42.1.0/24' } }]
 }
}
output networkId string = vnet.id
