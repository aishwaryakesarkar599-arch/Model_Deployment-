🧩 Microservices Application — Flask + Docker + Kubernetes
This project demonstrates a production-style Microservices Architecture using Python Flask, Docker, Docker-Compose, and Kubernetes.

The system contains four independent services:
| Service      | Port | purposes
 **Frontend** :  5000 - Sends API requests to backend.
 **Backend**  :  5000 - Responds with a JSON message.
 **Users**   : 5001  - Returns user-related information.
 **Items**   : 5002  - Returns a list of items.

🚀 Running with Docker-Compose (Development)
🧱 Build and start all services
>> docker-compose up --build
🛑 Stop services
>> docker-compose down

☸ Deploy to Kubernetes (Docker Desktop)
1️⃣ Enable Kubernetes in Docker Desktop
✔ Settings → Kubernetes → Enable Kubernetes → Apply

2️⃣ Create a namespace
kubectl create namespace demo

3️⃣ Apply all manifests
kubectl apply -n demo -f k8s/

4️⃣ Check running pods
kubectl get pods -n demo

5️⃣ Get service URL for frontend
kubectl get svc -n demo

🌐 Service Communication
User → Frontend UI → Backend API → JSON Response
Frontend Flask makes request:
BACKEND_URL = "http://backend:5000"