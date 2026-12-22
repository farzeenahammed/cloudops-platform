# CloudOps Platform

A hands-on CloudOps engineering project designed to monitor system resources, perform network diagnostics, and automate application health checks.

This project is being developed incrementally using practical DevOps and cloud engineering tools.

## Project Objectives

- Monitor Linux system resources.
- Check application health and availability.
- Perform basic network diagnostics.
- Automate health checks using Bash.
- Introduce Git-based version control.
- Progress towards containerization, CI/CD and cloud-native deployment.

## Current Features

| Feature | Description |
|---|---|
| Application Health | Flask-based health endpoint |
| System Monitoring | CPU, memory and disk usage |
| Uptime Monitoring | Linux system uptime |
| Network Diagnostics | DNS resolution and HTTPS connectivity |
| Health Automation | Bash script to test application endpoints |
| Logging | Persistent health-check results |

## Technology Stack

- **Operating System:** Ubuntu 24.04 LTS
- **Programming Language:** Python
- **Application Framework:** Flask
- **System Monitoring:** psutil
- **Automation:** Bash
- **Version Control:** Git and GitHub

## Project Structure

```text
cloudops-platform/
├── app/
│   └── app.py
├── config/
├── docs/
├── scripts/
│   └── health_check.sh
├── logs/
├── requirements.txt
├── .gitignore
└── README.md
```

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/farzeenahammed/cloudops-platform.git
cd cloudops-platform
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the application

```bash
python app/app.py
```

The application will be available at:

`http://127.0.0.1:5000`

## Available Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Application information |
| `/health` | Application health |
| `/system` | CPU, memory and disk metrics |
| `/system/uptime` | System uptime |
| `/network` | DNS and internet connectivity |

## Run Health Checks

With the Flask application running, open another terminal and execute:

```bash
./scripts/health_check.sh
```

The script checks all application endpoints and records the results in the health-check log.

## Development Roadmap

- [x] Linux fundamentals
- [x] Networking diagnostics
- [x] Bash health-check automation
- [x] Git and GitHub integration
- [ ] Docker containerization
- [ ] GitHub Actions CI/CD
- [ ] Terraform infrastructure as code
- [ ] Kubernetes deployment
- [ ] Prometheus and Grafana monitoring
- [ ] Cloud deployment

## Project Status

This is an actively evolving learning and portfolio project. Features and documentation will be updated as new DevOps technologies are integrated.

---

**Author:** Farzeen Ahammed

**Repository:** https://github.com/farzeenahammed/cloudops-platform
