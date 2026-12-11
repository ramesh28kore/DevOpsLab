#!/usr/bin/env bash
# Exercise 9 - build the image, load it into Minikube and deploy it in one step.
# Usage: ./deploy.sh [tag]        e.g. ./deploy.sh 1.1
set -euo pipefail

TAG="${1:-1.0}"
IMAGE="techfest-app:${TAG}"
HERE="$(cd "$(dirname "$0")" && pwd)"
APP_DIR="${HERE}/../exp07-flask-app"

echo "==> Checking Minikube"
minikube status >/dev/null 2>&1 || minikube start --driver=docker

echo "==> Building ${IMAGE}"
docker build -t "${IMAGE}" "${APP_DIR}"

echo "==> Loading image into Minikube"
minikube image load "${IMAGE}"

echo "==> Applying manifests"
kubectl apply -f "${HERE}/deployment.yaml"
kubectl apply -f "${HERE}/service.yaml"

echo "==> Rolling out ${IMAGE}"
kubectl set image deployment/techfest-app techfest="${IMAGE}"
kubectl set env deployment/techfest-app APP_VERSION="${TAG}"
kubectl rollout status deployment/techfest-app --timeout=120s

kubectl get pods -l app=techfest -o wide
echo "==> App URL: $(minikube service techfest-service --url)"
