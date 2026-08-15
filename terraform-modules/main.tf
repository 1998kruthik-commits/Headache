module "resource_group" {
  source = "../../modules/resource_group"
  name     = var.resource_group_name
  location = var.location
}

module "storage_account" {
  source = "../../modules/storage_account"
  name                     = var.storage_account_name
  resource_group_name      = azurerm_resource_group.example.name
  location                 = azurerm_resource_group.example.location
  account_tier             = "Standard"
  account_replication_type = "GRS"

  tags = {
    environment = var.environment
  }
}