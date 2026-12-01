variable "region" {
  type    = string
  default = "eu-north-1"
}
variable "vpc_id" {
  type = string
}
variable "subnet_id" {
  type = string
}
variable "key_name" {
  type = string
}
variable "ssh_cidr" {
  type = string
  validation {
    condition     = can(cidrhost(var.ssh_cidr, 0)) && endswith(var.ssh_cidr, "/32")
    error_message = "Provide a single trusted IPv4 address with /32."
  }
}
variable "instance_type" {
  type    = string
  default = "t3.micro"
}
variable "repo_url" {
  type = string
  validation {
    condition     = can(regex("^https://github\\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\\.git$", var.repo_url))
    error_message = "Use the HTTPS URL of your public StudyFlow GitHub repository. Do not include credentials."
  }
}
