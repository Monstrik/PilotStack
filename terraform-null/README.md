Terraform Null Demo

A safe, no-cloud Terraform configuration that demonstrates `terraform init/plan/apply` using the `null` provider and a `local-exec` provisioner.

Usage
```
terraform init
terraform plan
terraform apply -auto-approve
```

What happens
- A `null_resource` is created with a `local-exec` provisioner that simply echoes a message locally.
- No cloud credentials or external accounts are required.

Customize
- You can change the message via a variable:
```
terraform apply -var="demo_message=Custom message" -auto-approve
```

Cleanup
```
terraform destroy -auto-approve
```
