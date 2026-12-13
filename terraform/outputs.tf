output "network_name" {
  description = "Name of the Docker network created by Terraform."
  value       = docker_network.sms_network.name
}

output "volume_name" {
  description = "Name of the Docker volume created by Terraform."
  value       = docker_volume.sms_postgres_data.name
}

output "container_name" {
  description = "Name of the PostgreSQL Docker container created by Terraform."
  value       = docker_container.postgres.name
}

output "host_port" {
  description = "Host port mapped to the Terraform PostgreSQL container."
  value       = docker_container.postgres.ports[0].external
}
