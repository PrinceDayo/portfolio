terraform {
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 4.0"
    }
  }
}

provider "azurerm" {
  features {}
}

variable "resource_group_name" {
  type = string
}

variable "location" {
  type = string
}

resource "azurerm_virtual_network" "lab" {
  name                = "portfolio-lab-vnet"
  location            = var.location
  resource_group_name = var.resource_group_name
  address_space       = ["10.43.0.0/16"]
}
