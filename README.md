# CloudOps Platform

A hands-on CloudOps and DevOps engineering project built to monitor system resources, perform network diagnostics, automate health checks, and demonstrate containerization and Continuous Integration practices.

The project is developed incrementally, with practical implementation, testing, documentation, and version control at every milestone.

**Repository:** [github.com/farzeenahammed/cloudops-platform](https://github.com/farzeenahammed/cloudops-platform)

## Project Objectives

- Monitor Linux system resources and application health.
- Perform DNS and network connectivity diagnostics.
- Automate application health checks using Bash.
- Build and manage Docker containers.
- Run a multi-container application using Docker Compose and Nginx.
- Automate application testing and Docker builds using GitHub Actions.
- Introduce Infrastructure as Code using Terraform.
- Learn AWS architecture and cloud operations.
- Explore Kubernetes and application monitoring.

## Current Features

| Feature | Description |
|---|---|
| Application Health | Flask-based health endpoint |
| System Monitoring | CPU, memory and disk usage using psutil |
| Uptime Monitoring | System uptime information |
| Network Diagnostics | DNS resolution and HTTPS connectivity checks |
| Health Automation | Bash script to test application endpoints |
| Logging | Health-check results recorded in log files |
| Automated Testing | Five automated Flask API endpoint tests |
| Containerization | Docker image using Python 3.12 slim |
| Container Security | Application runs as a non-root user |
| Reverse Proxy | Nginx forwards HTTP requests to Flask/Gunicorn |
| CI Pipeline | GitHub Actions runs tests and builds Docker images |
| Container Runtime Testing | CI starts the Docker container and checks `/health` |

## Technology Stack

| Category | Technologies |
|---|---|
| Operating System | Ubuntu 24.04 LTS |
| Programming | Python |
| Application Framework | Flask |
| System Monitoring | psutil |
| Application Server | Gunicorn |
| Automation | Bash |
| Version Control | Git and GitHub |
| Containerization | Docker and Docker Compose |
| Reverse Proxy | Nginx |
| Automated Testing | Python unittest |
| CI | GitHub Actions |
| Infrastructure as Code | Terraform 1.17.3 – fundamentals completed |
| Cloud Platform | AWS – upcoming |
| Orchestration | Kubernetes – planned |
| Monitoring | Prometheus and Grafana – planned |

## Architecture

The current containerized architecture consists of two services:

```text
             Client / Browser
                    |
                    | HTTP :80
                    |
               Nginx Proxy
                    |
                    | Docker network
                    |
             Flask Application
                 Gunicorn
                    |
                    |
             CloudOps API
                    |
          System / Network Metrics
```

Docker Compose manages the Flask application and Nginx services.

The Flask application listens internally on port 5000. Nginx exposes port 80 to the host and forwards requests to Flask.

## Project Structure

```text
cloudops-platform/
├── .github/
│   └── workflows/
│       └── ci.yaml
├── app/
│   └── app.py
├── config/
├── docs/
│   └── CHANGELOG.md
├── logs/
├── nginx/
│   └── default.conf
├── scripts/
│   └── health_check.sh
├── tests/
│   └── test_app.py
├── .dockerignore
├── .gitignore
├── compose.yaml
├── Dockerfile
├── README.md
└── requirements.txt
```

## Local Development Setup

### 1. Clone the repository

```bash
git clone https://github.com/farzeenahammed/cloudops-platform.git
cd cloudops-platform
```

### 2. Create a Python virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Flask application

```bash
python app/app.py
```

The application will be available at:

`http://127.0.0.1:5000`

## Available API Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Application information |
| `/health` | Application health |
| `/system` | CPU, memory and disk metrics |
| `/system/uptime` | System uptime |
| `/network` | DNS and internet connectivity |

## Run Automated Tests

From the project root:

```bash
python -m unittest discover -s tests -v
```

The test suite currently covers all five API endpoints.

## Docker Setup

Build the Docker image:

```bash
sudo docker build -t cloudops-platform .
```

Run the application container:

```bash
sudo docker run -d \
  --name cloudops-app-test \
  -p 5000:5000 \
  cloudops-platform
```

Test the application:

```bash
curl http://localhost:5000/health
```

Remove the test container:

```bash
sudo docker rm -f cloudops-app-test
```

## Docker Compose

Start the complete application stack:

```bash
sudo docker compose up -d --build
```

Check running services:

```bash
sudo docker compose ps
```

Test the application through Nginx:

```bash
curl http://localhost/health
```

Stop the services:

```bash
sudo docker compose down
```

## Continuous Integration – GitHub Actions

The project uses GitHub Actions to automate validation whenever changes are pushed to the `main` branch or a pull request targets `main`.

### Current CI workflow

1. Checkout the repository.
2. Set up Python 3.12.
3. Install application dependencies.
4. Run automated Flask API tests.
5. Build the Docker image.
6. Start and test a standalone Docker container.
7. Validate Docker Compose configuration.
8. Start Flask and Nginx using Docker Compose.
9. Test `/health` and `/system` through Nginx.
10. Clean up temporary containers and networks.

The pipeline validates application correctness, Docker image construction,
container runtime behaviour, and multi-container integration.

Workflow configuration:

`.github/workflows/ci.yaml`

## Development Roadmap

- [x] Linux fundamentals
- [x] Networking diagnostics
- [x] Bash health-check automation
- [x] Git and GitHub integration
- [x] Flask application and API endpoints
- [x] Automated application tests
- [x] Docker containerization
- [x] Docker Compose multi-container setup
- [x] Nginx reverse proxy
- [x] GitHub Actions CI workflow
- [x] Docker image build in CI
- [x] Docker container runtime test in CI
- [x] Docker Compose integration testing in CI
- [x] Terraform installation and fundamentals
- [x] Terraform resource lifecycle management
- [x] Terraform variables, validation and outputs
- [x] Terraform state inspection and management
- [ ] AWS Solutions Architect practical architecture
- [ ] AWS infrastructure design and cost analysis
- [ ] Kubernetes fundamentals and deployment
- [ ] Prometheus and Grafana monitoring
- [ ] Cloud deployment

## Documentation

Engineering activities and implementation milestones are recorded in:

`docs/CHANGELOG.md`

## Project Status

This is an actively evolving learning and portfolio project. Each milestone is implemented, tested, documented, and committed to GitHub.

The current focus is strengthening CI validation and preparing for Infrastructure as Code and AWS architecture.

---

**Author:** Farzeen Ahammed

**Repository:** [CloudOps Platform](https://github.com/farzeenahammed/cloudops-platform)
