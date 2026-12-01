# AWS Level 3 deployment plan

Reference: APL Level 3 Iteration 3 (Terraform + user-data + Bash deployment). The course samples contain historical account-specific values; do not reuse them.

1. Confirm AWS region, VPC, subnet, permitted instance type, key pair, public repository URL and budget in the student's own account.
2. Use Terraform to create a dedicated EC2 instance and security group. Restrict SSH to the student's current IP; serve the public landing page and HTTPS as needed. Do not share any existing APL infrastructure.
3. Use a user-data script to install Python, Git and Nginx, clone the student's repository, install dependencies in a virtual environment and configure a non-root systemd Gunicorn service. Run one worker to preserve the in-memory rate limit.
4. Configure the API key and demo code on the instance through a restricted-permission environment file; never place them in Terraform variables, user-data, Git or state. Establish HTTPS before enabling remote AI requests. The public demo must not expose an unprotected paid API.
5. Verify cloud-init, systemd, HTTPS, `/health` and the four learning tools. Record the URL and evidence in QA notes.
6. Shut down or destroy only the dedicated resources when no longer needed, after explicit review of the exact Terraform plan.

The `infra/` directory contains a draft Terraform configuration and Bash user-data for Ubuntu EC2. Fill the actual variables only after account/network verification. Run `terraform init`, `terraform validate` and `terraform plan`; review the costs and exact resources before applying. HTTP intentionally blocks all `/api/` requests. After establishing a trusted HTTPS certificate for a confirmed hostname, configure the HTTPS Nginx server to proxy `/api/` to the loopback backend while redirecting HTTP to HTTPS. Test that HTTP cannot accept access codes. Configure `/etc/studyflow.env` with the API key and strong access code via a private terminal, restrict permissions to root, then restart the service. No secrets belong in Git, Terraform or cloud-init.

No AWS resources have been created by the initial implementation. Terraform configuration still requires the approved environment details and TLS strategy.
