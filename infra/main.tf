terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.region
}

module "exports" {
  source      = "./modules/storage"
  bucket_name = "orders-prod-customer-exports"
}
