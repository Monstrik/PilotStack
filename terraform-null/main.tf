terraform {
  required_version = ">= 1.3.0"
  required_providers {
    null = {
      source  = "hashicorp/null"
      version = ">= 3.2.0"
    }
  }
}

provider "null" {}

variable "demo_message" {
  type        = string
  description = "Message to echo during apply"
  default     = "Hello from Terraform null_resource!"
}

resource "null_resource" "demo" {
  triggers = {
    message = var.demo_message
    timestamp = timestamp()
  }

  provisioner "local-exec" {
    command = "echo ${self.triggers.message}"
  }
}

output "demo_output" {
  value       = "Applied at ${timestamp()}"
  description = "When the demo was applied"
}
