variable "network_name" {
  type        = string
  description = "Name of the Docker network for Terraform-managed PostgreSQL."
  default     = "sms-tf-network"
}

variable "volume_name" {
  type        = string
  description = "Name of the Docker volume for Terraform-managed PostgreSQL data."
  default     = "sms-tf-postgres-data"
}

variable "container_name" {
  type        = string
  description = "Name of the Terraform-managed PostgreSQL Docker container."
  default     = "sms-tf-db"
}

variable "postgres_image" {
  type        = string
  description = "Docker image reference for PostgreSQL."
  default     = "postgres:17-alpine"
}

variable "postgres_host_port" {
  type        = number
  description = "Host port mapped to PostgreSQL port 5432."
  default     = 5434
}

variable "postgres_db" {
  type        = string
  description = "PostgreSQL database name."
  default     = "student_management_tf"
}

variable "postgres_user" {
  type        = string
  description = "PostgreSQL database user."
  default     = "sms_tf_user"
}

variable "postgres_password" {
  type        = string
  description = "PostgreSQL database password."
  sensitive   = true
}
