// Terraform mínimo para crear un repositorio ECR en AWS
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = ">= 4.0"
    }
  }
}

provider "aws" {
  # Usa la configuración local de AWS (~/.aws/credentials/env vars)
  region = "us-east-1"
}

resource "aws_ecr_repository" "app" {
  name                 = "flask-example"
  image_tag_mutability = "MUTABLE"
}
