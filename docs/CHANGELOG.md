# CloudOps Platform – Engineering Changelog

This document records implementation milestones, technical changes, testing activities, and learning outcomes throughout the CloudOps Platform project.

The changelog is maintained alongside the source code to provide a traceable engineering history.

---

## 2026-12-30 – Terraform Fundamentals (Lessons 1–3)

### Implemented

- Installed Terraform 1.17.3 on Ubuntu 24.04.
- Created a dedicated Terraform learning workspace.
- Practised Infrastructure as Code using the built-in `terraform_data` resource.
- Implemented resource creation, in-place updates and replacement.
- Practised Terraform initialization, formatting and validation.
- Created input variables using `variables.tf`.
- Configured variable values using defaults, environment variables and `terraform.tfvars`.
- Implemented variable validation to restrict supported environment names.
- Created output values using `outputs.tf`.
- Inspected Terraform state using Terraform CLI commands.
- Practised resource destruction and state verification.

### Validation

- Successfully initialized and validated Terraform configurations.
- Created and updated Terraform resources.
- Verified resource replacement using `triggers_replace`.
- Tested variable overrides and precedence.
- Confirmed invalid environment values were rejected by validation.
- Successfully destroyed practice resources and verified the state was empty.

### Learning Outcomes

- Infrastructure as Code fundamentals.
- Terraform Core and resource lifecycle.
- Terraform providers and built-in functionality.
- Input variables and variable validation.
- Terraform outputs.
- Variable precedence.
- Terraform state files and state inspection.
- Terraform plan, apply and destroy workflows.

**Note:** These exercises used Terraform's built-in `terraform_data` resource. AWS infrastructure provisioning has not yet been performed.



## 2026-12-28 – GitHub Actions CI and Docker Runtime Testing

### Implemented

- Configured GitHub Actions using `.github/workflows/ci.yaml`.
- Set up Python 3.12 in the GitHub Actions runner.
- Automated dependency installation.
- Integrated Python unittest discovery.
- Added automated testing for five Flask API endpoints.
- Added Docker image building to the CI workflow.
- Added Docker container runtime testing.
- Configured an HTTP health check against `/health`.
- Added automatic cleanup of the temporary CI test container.

### Validation

- All five application tests passed.
- Docker image built successfully.
- Container started successfully in GitHub Actions.
- HTTP health endpoint returned a healthy response.
- Temporary container cleanup executed.

### Learning Outcomes

- Continuous Integration fundamentals.
- GitHub Actions workflow structure.
- Docker image building in CI.
- Difference between Docker images and containers.
- Container startup and runtime validation.
- HTTP-based container health testing.
- CI failure testing and recovery.

---

## 2026-12-27 – Docker Image Build in CI

### Implemented

- Added Docker image building to the GitHub Actions workflow.
- Configured the image tag as `cloudops-platform:ci`.

### Validation

- Docker image built successfully in the GitHub-hosted runner.
- Dockerfile instructions executed successfully.
- Image exported and tagged successfully.

### Learning Outcomes

- Docker build context.
- Dockerfile instructions and image layers.
- Base images and dependency installation.
- Docker build caching.
- Difference between local Docker builds and CI builds.

---

## 2026-12-26 – Docker Application Configuration

### Implemented

- Created a Dockerfile based on `python:3.12-slim`.
- Installed Python application dependencies inside the image.
- Configured a non-root application user.
- Configured Gunicorn as the application server.
- Added a Docker health check.
- Configured Nginx as a reverse proxy.
- Introduced Docker Compose for multi-container orchestration.
- Practised Docker volumes and bind mounts.

### Validation

- Built the application Docker image.
- Started Flask and Nginx containers.
- Verified application access through Nginx.
- Tested application health using HTTP requests.
- Practised container, volume, network and log inspection.

### Learning Outcomes

- Dockerfile and image construction.
- Container lifecycle.
- Docker Compose.
- Docker networking.
- Named volumes and bind mounts.
- Nginx reverse proxy.
- Non-root container execution.
- Docker health checks.

---

## 2026-12-23 to 2026-12-26 – Automated Application Testing

### Implemented

- Created `tests/test_app.py`.
- Introduced Python unittest.
- Added tests for application health, home, system metrics, uptime and network endpoints.
- Mocked DNS resolution and network connectivity in the network endpoint test.

### Validation

- All five API endpoint tests passed locally.
- Tested failure behaviour by deliberately introducing an incorrect expected HTTP status code.
- Confirmed GitHub Actions detected the failing test.
- Restored the correct expected status code and confirmed the pipeline passed.

### Learning Outcomes

- Unit testing fundamentals.
- Test assertions.
- Flask test client.
- Mocking external dependencies.
- Negative testing.
- CI failure detection and recovery.

---

## Earlier Milestones – CloudOps Application Foundation

### Implemented

- Created the Flask-based CloudOps Platform.
- Added application health endpoint.
- Added CPU, memory and disk monitoring.
- Added system uptime information.
- Added network diagnostics.
- Created Bash health-check automation.
- Added health-check logging.
- Established Git and GitHub version control.

### Learning Outcomes

- Linux administration.
- Networking fundamentals.
- Python and Flask.
- psutil system monitoring.
- Bash automation.
- Git workflow and repository management.

---

## Upcoming Milestones

- Terraform AWS provider configuration and authentication.
- AWS Solutions Architect architecture exercises.
- AWS infrastructure provisioning and cost estimation.
- Kubernetes fundamentals and deployment.
- Prometheus and Grafana monitoring.
- Cloud deployment.
---

**Project:** CloudOps Platform

**Repository:** https://github.com/farzeenahammed/cloudops-platform
