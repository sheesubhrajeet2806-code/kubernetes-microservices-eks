# 🚀 Kubernetes Microservices Deployment on AWS EKS

![AWS](https://img.shields.io/badge/AWS-EKS-FF9900?logo=amazonwebservices)
![Kubernetes](https://img.shields.io/badge/Kubernetes-Orchestration-326CE5?logo=kubernetes)
![Docker](https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker)
![Helm](https://img.shields.io/badge/Helm-Package%20Management-0F1689?logo=helm)
![NGINX](https://img.shields.io/badge/NGINX-Ingress-009639?logo=nginx)
![Linux](https://img.shields.io/badge/Linux-Environment-FCC624?logo=linux)

## 📌 Project Overview

This hands-on DevOps project demonstrates the end-to-end deployment of a containerized microservices application on Amazon Elastic Kubernetes Service (EKS).

The project covers cloud infrastructure provisioning, Docker containerization, container registry management, Kubernetes orchestration, ingress-based traffic routing, Helm package management, application health monitoring, and automatic horizontal pod scaling.

## 🎯 Project Objectives

- Deploy containerized frontend and backend microservices on AWS EKS.
- Build Docker images and push them to Amazon ECR.
- Configure Kubernetes Deployments and Services.
- Implement path-based routing using NGINX Ingress.
- Create custom Helm charts for application management.
- Configure liveness and readiness probes.
- Implement CPU-based Horizontal Pod Autoscaling.
- Perform load testing, troubleshooting, and resource cleanup.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| AWS EKS | Managed Kubernetes cluster |
| Amazon EC2 | Kubernetes worker nodes |
| Amazon ECR | Container image registry |
| Amazon VPC | Cloud networking |
| Docker | Application containerization |
| Kubernetes | Container orchestration |
| NGINX Ingress | External traffic routing |
| Helm | Kubernetes package management |
| Python Flask | Backend REST API |
| HTML, CSS, JavaScript | Frontend application |
| Metrics Server | Resource utilization monitoring |
| Linux & AWS CloudShell | Infrastructure and application management |

## 🏗️ Project Architecture

```mermaid
flowchart TD
    A[User / Browser] --> B[AWS Load Balancer]
    B --> C[NGINX Ingress Controller]

    subgraph EKS[Amazon EKS Cluster]
        C -->|Root Path| D[Frontend Service]
        C -->|API Path| E[Backend Service]
        D --> F[Frontend Deployment]
        E --> G[Backend Deployment]
        F --> H[Frontend Pods]
        G --> I[Backend Pods]
        J[Horizontal Pod Autoscaler] --> G
        K[Metrics Server] --> J
        L[Helm Charts] -.-> F
        L -.-> G
    end

    M[Amazon ECR] -. Container Images .-> H
    M -. Container Images .-> I
```

## ☁️ Infrastructure Configuration

| Resource | Configuration |
|---|---|
| AWS Region | ap-south-1 — Mumbai |
| EKS Cluster | devops-eks-cluster |
| Managed Node Group | devops-worker-nodes |
| EC2 Instance Type | t3.medium |
| Desired Worker Nodes | 2 |
| Application Namespace | devops-app |
| Frontend Replicas | 2 |
| Backend Replicas | 2–5 |
| HPA CPU Target | 50% |
| Helm Release | microservices-app |

## ⚙️ Implementation Workflow

### 1. AWS Infrastructure Provisioning

- Configured AWS CloudShell and required command-line tools.
- Provisioned an EKS cluster with a dedicated VPC and managed worker nodes.
- Configured Kubernetes cluster connectivity using kubectl.

### 2. Application Development and Containerization

- Developed a frontend application using HTML, CSS, and JavaScript.
- Developed a Python Flask backend REST API.
- Created separate Dockerfiles for both microservices.
- Built and pushed versioned Docker images to Amazon ECR.

### 3. Kubernetes Deployment

- Created a dedicated application namespace.
- Configured frontend and backend Deployments.
- Configured ClusterIP Services for internal communication.
- Defined CPU and memory requests and limits.

### 4. NGINX Ingress Configuration

- Installed the NGINX Ingress Controller using Helm.
- Provisioned an AWS Load Balancer.
- Configured path-based routing for frontend and backend services.
- Verified external application accessibility.

### 5. Health Monitoring and Self-Healing

- Configured liveness and readiness probes.
- Verified application health endpoints.
- Tested Kubernetes self-healing by deleting a running backend pod and observing its automatic replacement.

### 6. Helm Package Management

- Developed a custom Helm chart.
- Parameterized container images, resource limits, services, and ingress configuration.
- Performed Helm installation, upgrades, and rollback.
- Validated chart configuration using Helm lint.

### 7. Horizontal Pod Autoscaling

- Configured and verified Kubernetes Metrics Server.
- Implemented CPU-based Horizontal Pod Autoscaling.
- Generated application traffic using a temporary load-generator pod.
- Verified automatic scale-up and scale-down.

## 📈 Autoscaling Configuration

| Parameter | Value |
|---|---|
| Target Deployment | backend-deployment |
| Minimum Replicas | 2 |
| Maximum Replicas | 5 |
| CPU Utilization Target | 50% |
| Scaling Metric | CPU utilization |

The backend Deployment automatically increases its replica count when CPU utilization exceeds the configured target and scales down after the workload decreases.

## 🔍 Application Endpoints

| Endpoint | Purpose |
|---|---|
| / | Frontend application |
| /api | Backend API response |
| /health | Backend liveness check |
| /ready | Backend readiness check |
| /api/load | CPU load testing |

The health and readiness endpoints are used internally by Kubernetes probes.

## 📂 Repository Structure

```text
kubernetes-microservices-eks/
├── frontend/
│   ├── index.html
│   └── Dockerfile
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
├── k8s/
│   └── Kubernetes manifests
├── helm/
│   └── microservices-app/
│       ├── Chart.yaml
│       ├── values.yaml
│       └── templates/
├── screenshots/
├── cluster.yaml
└── README.md
```

## 🧩 Challenges and Troubleshooting

| Challenge | Resolution |
|---|---|
| NGINX Ingress returned HTTP 404 | Corrected ingress hostname and routing configuration |
| Helm command unavailable | Installed Helm and configured the executable path |
| Existing resources could not be directly managed by Helm | Added Helm ownership labels and annotations |
| Frontend replicas were not updating during Helm upgrade | Restored the missing Deployment template and validated the chart |
| Metrics API unavailable | Investigated APIService endpoints and corrected the Metrics Server Service selector |

## 📸 Implementation Screenshots

Practical implementation screenshots are organized in the `screenshots/` directory, covering:

- AWS EKS cluster and worker nodes
- Amazon ECR container images
- Kubernetes Deployments and Services
- NGINX Ingress and AWS Load Balancer
- Helm release history
- Liveness and readiness probes
- Metrics Server resource utilization
- HPA scale-up and scale-down testing
- Final working application and backend API response

## ✅ Project Outcomes

- Successfully deployed containerized microservices on Amazon EKS.
- Established external application access through NGINX Ingress.
- Implemented Kubernetes health monitoring and self-healing.
- Managed application deployments using custom Helm charts.
- Validated CPU-based automatic pod scaling through practical load testing.
- Gained hands-on experience troubleshooting Kubernetes and AWS infrastructure.

## 💰 Resource Cleanup

All project-related AWS infrastructure was removed after successful implementation and testing to avoid unnecessary ongoing cloud charges.

The application is no longer hosted live. Source code, configuration files, and implementation screenshots are retained for documentation and portfolio purposes.

## 🎓 Skills Demonstrated

AWS Cloud Infrastructure | Docker | Kubernetes | Amazon EKS | Amazon ECR | Helm | NGINX Ingress | Horizontal Pod Autoscaling | Linux | Cloud Networking | Resource Monitoring | Infrastructure Troubleshooting

---

This project was completed as a hands-on DevOps learning and portfolio project.
