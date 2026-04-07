terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "ap-northeast-1"  # Tokyo
}

# Mock DevOps Server (t3.micro free tier eligible)
resource "aws_instance" "devops_server" {
  ami           = "ami-0c02fb55956c7d316"  # Ubuntu 22.04 Tokyo
  instance_type = "t3.micro"

  tags = {
    Name = "DevOps-Bundle-Server"
  }
}

# S3 for logs/assets
resource "aws_s3_bucket" "devops_logs" {
  bucket = "devops-logs-${random_string.suffix.result}"
}

resource "random_string" "suffix" {
  length  = 8
  special = false
  upper   = false
}
