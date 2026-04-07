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

resource "aws_instance" "demo_server" {
  ami           = "ami-0c02fb55956c7d316"  # Ubuntu 22.04 Tokyo
  instance_type = "t3.micro"
  tags = {
    Name = "DevOps Demo"
    Monitoring = "Prometheus"
  }
  user_data = """#cloud-config
packages:
  - prometheus-node-exporter
runcmd:
  - systemctl start prometheus-node-exporter
"""
}
