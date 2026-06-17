# Uptime Monitor

## Overview

This project is a lightweight uptime monitoring application that periodically checks registered URLs and displays their current status and response time.

The application consists of:

* FastAPI Backend
* React Frontend
* SQLite Database
* APScheduler for periodic URL checks
* Docker Compose for local deployment

---

## Repository Structure

```text
uptime-monitor/
│
├── backend/
│   ├── app.py
│   ├── database.py
│   ├── models.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── src/
│   │   └── App.js
│   ├── package.json
│   └── Dockerfile
│
├── docker-compose.yml
├── README.md
Readm
```

---

## Architecture

```text
React Frontend
       |
       v
 FastAPI Backend
       |
       v
    SQLite
       |
       v
 APScheduler
       |
       v
 URL Health Checks
```

---

## Features

* Register URLs for monitoring
* Periodic health checks every minute
* Store HTTP status code
* Store response time
* Store timestamp of each check
* Display UP/DOWN status
* Dockerized deployment

---

## API Endpoints

### Add URL

```http
POST /urls
```

Request:

```json
{
  "url": "https://example.com"
}
```

---

### Get Monitored URLs

```http
GET /urls
```

Response:

```json
[
  {
    "id": 1,
    "url": "https://example.com",
    "status": "UP",
    "response_time": 120
  }
]
```

---

## Local Setup

### Prerequisites

* Docker
* Docker Compose

---

## Start Application

Run:

```bash
docker compose up --build
```

This starts:

* Backend on port 8000
* Frontend on port 3000

---

## Access Application

Frontend:

```text
http://localhost:3000
```

Backend Swagger UI:

```text
http://localhost:8000/docs
```

---

## Testing Steps

### Test Healthy URL

Add:

```text
https://example.com
```

Expected Result:

```text
Status: UP
Response Time: > 0 ms
```

---

### Test Invalid URL

Add:

```text
https://invalid-test-url-1234.com
```

Expected Result:

```text
Status: DOWN
Response Time: 0 ms
```

Wait one scheduler cycle (1 minute) and refresh the dashboard.

---

## Database Schema

### URLs Table

```text
id
url
```

### Health Checks Table

```text
id
url_id
status_code
response_time
timestamp
```

---

## Monitoring Logic

Every minute APScheduler executes:

```python
check_urls()
```

The function:

1. Reads all registered URLs
2. Sends HTTP GET request
3. Measures response time
4. Stores results in database
5. Updates latest status

---

## Docker Components

### Backend Container

Runs:

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

### Frontend Container

Runs:

```bash
npm start
```

### Orchestration

```bash
docker compose up --build
```

starts the complete environment.

---

## Deployment Sketch (AWS)

For production deployment, the MVP could be hosted as:

```text
Internet
   |
Application Load Balancer
   |
ECS Fargate
   |
FastAPI Container
   |
RDS PostgreSQL
```

Frontend can be hosted using:

```text
S3 Static Website Hosting
or
CloudFront
```

---

## Future Improvements

* Authentication
* Historical charts
* Retry logic
* Alerting (Email/Slack)
* PostgreSQL instead of SQLite
* Kubernetes deployment
* Prometheus metrics

---

## Author

Rahul Gupta
