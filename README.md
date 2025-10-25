🐳 Flask + Redis Multi-Container Project (Docker Compose)

I built a fully containerized multi-service web application using Flask, Redis, and NGINX, managed entirely through Docker Compose.
This project taught me how to orchestrate containers, manage persistent data, use environment variables, and scale applications — all essential DevOps and cloud deployment skills.

💠 Key Topics I Covered

Multi-Container Architecture: Connected Flask (app) and Redis (database) containers using Docker Compose.

Persistent Storage: Configured Docker volumes to retain Redis data between restarts.

Environment Variables: Made the Flask app dynamic by reading Redis host and port from env variables.

Scaling Services: Used Compose’s --scale feature to run multiple Flask instances.

Load Balancing: Integrated NGINX as a reverse proxy to distribute traffic evenly across Flask containers.

Networking: Enabled internal communication through Docker’s virtual bridge network.

Production Awareness: Practiced rebuilds (--build), clean shutdowns (docker compose down), and data persistence.
