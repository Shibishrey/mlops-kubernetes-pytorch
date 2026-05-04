# Cloud-Native AI Deployment using Docker, Kubernetes, PyTorch, GPU Computing, and Monitoring

## Project Overview
This repository provides a complete, beginner-to-intermediate level MLOps project. It demonstrates how to take a simple PyTorch machine learning model (Linear Regression), containerize it using Docker, deploy it to a Kubernetes cluster (Minikube), expose it as a web service, and monitor its resource usage.

## Technologies Used
* **Python & PyTorch**: For building and training the Machine Learning model.
* **Flask**: To serve the model as a REST API.
* **Docker**: To containerize the application and its dependencies.
* **Kubernetes (Minikube)**: For orchestrating the container deployment.
* **Metrics Server**: For monitoring CPU and memory utilization.

## Directory Structure
```text
.
├── Dockerfile             # Instructions to build the Docker image
├── README.md              # Project documentation
├── k8s/                   # Kubernetes configuration files
│   ├── deployment.yaml    # Deployment manifest
│   └── service.yaml       # Service manifest
├── model.py               # PyTorch model and Flask API
├── monitoring/            # Monitoring setup instructions
│   └── commands.txt       
├── requirements.txt       # Python dependencies
└── screenshots/           # (Placeholder) Output screenshots
```

## Step-by-Step Setup Guide

### 1. Prerequisites
Ensure you have the following installed on your machine:
* Docker
* Minikube
* kubectl

### 2. Local Testing (Optional)
You can run the application locally without Docker or Kubernetes:
```bash
pip install -r requirements.txt
python model.py
```

### 3. Build the Docker Image
We need to build the Docker image inside Minikube's Docker daemon so that Minikube can access it without pushing to a registry like Docker Hub.

Start Minikube:
```bash
minikube start
```

Point your terminal to use Minikube's Docker daemon:
```bash
# For Linux/macOS
eval $(minikube docker-env)

# For Windows (PowerShell)
& minikube -p minikube docker-env | Invoke-Expression
```

Build the image:
```bash
docker build -t pytorch-mlops-app:latest .
```

### 4. Deploy to Kubernetes
Apply the Kubernetes manifests to create the Deployment and the Service.

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

Check the status of your Pods and Services:
```bash
kubectl get pods
kubectl get services
```

### 5. Access the Application
Since we exposed the service using a `NodePort`, we can access it via Minikube.
Get the URL for the service:
```bash
minikube service pytorch-mlops-service --url
```

Test the API endpoints (replace `<URL>` with the output from the previous command):
* **Health Check**: `curl <URL>/`
* **Train Model**: `curl -X POST <URL>/train`
* **Predict**: `curl -X POST -H "Content-Type: application/json" -d '{"input": 5.0}' <URL>/predict`

### 6. GPU Computing (CUDA)
The `Dockerfile` uses a CUDA-enabled PyTorch base image. If your host machine has a compatible NVIDIA GPU and you configure Minikube to use the GPU (using `--gpus all`), the PyTorch script will automatically detect and utilize the GPU.
You can uncomment the `nvidia.com/gpu: 1` line in `k8s/deployment.yaml` to request GPU resources in Kubernetes.

### 7. Monitoring
Enable the metrics server to monitor resource usage:
```bash
minikube addons enable metrics-server
```

Wait a minute, then check the metrics:
```bash
kubectl top nodes
kubectl top pods
```
*(For more details, see `monitoring/commands.txt`)*

## Outputs & Explanation
* **Training Output**: The `/train` endpoint trains the model dynamically and returns the final loss along with the device used (`cpu` or `cuda`).
* **Prediction Output**: The `/predict` endpoint uses the trained model to infer a result.
* **Kubernetes Orchestration**: Minikube ensures the pod stays running. The Service makes it accessible.

## Screenshots
*(You should add screenshots of your terminal outputs here)*
* `docker build` output
* `kubectl get pods` and `kubectl get services`
* API response via `curl` or Postman
* `kubectl top nodes` showing metrics

## Conclusion
This project demonstrates the foundational steps of modern MLOps. Containerizing a model ensures consistency across environments, Kubernetes provides scaling and reliability, and metrics server offers essential observability.
