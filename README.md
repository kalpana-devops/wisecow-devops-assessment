# Wisecow Containerization, Kubernetes TLS & CI/CD Assessment

## Overview
Complete solution for the **AccuKnox DevOps Trainee Practical Assessment**:

1. **Containerization & Kubernetes Deployment:** Dockerized Wisecow (`daivashala/wisecow:latest`) and deployed on Kubernetes with a `ClusterIP` Service and NGINX Ingress secured with TLS (`https://wisecow.local`).
2. **CI/CD Pipeline:** Automated Docker image builds and Kubernetes deployments via GitHub Actions (`.github/workflows/ci-cd.yml`) using a `self-hosted` runner.
3. **Automation Scripts (`scripts/`):** Python scripts for System Health Monitoring (`system_health.py`) and Application HTTP Uptime Checking (`app_health.py`).

## Repository Structure

```text
wisecow-devops-assessment/
├── .github/
│   └── workflows/
│       └── ci-cd.yml        # Automated build, push, and K8s rollout pipeline
├── k8s/                     # Kubernetes Deployment, Service, Ingress & TLS manifests
├── scripts/                 # System & application health monitoring Python scripts
├── screenshots/             # Verification screenshots
├── Dockerfile               # Container image definition for Wisecow
├── wisecow.sh               # Application entry script
└── README.md
