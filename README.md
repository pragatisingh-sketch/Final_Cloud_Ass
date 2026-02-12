
# ☁️ Cloud Run Health Monitoring Dashboard

A Flask-based system monitoring dashboard deployed on **Google Cloud Run** that reads real-time container metrics using Linux `/proc` files and displays system health with logs and a modern UI.

This project demonstrates:
- Linux shell scripting
- Containerization (Docker)
- Serverless deployment (Cloud Run)
- System monitoring using `/proc`

---

# 🚀 Features

- Real-time CPU monitoring using `/proc/stat`
- Memory usage monitoring using `/proc/meminfo`
- Health score calculation
- Beautiful dashboard UI
- Log history tracking
- JSON API endpoint
- Docker containerized
- Cloud Run deployed

---

# 📁 Project Structure

```

Final_Cloud_Ass/
│
├── deploy_app/
│   ├── main.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── history.log
│
├── sys_check.sh
└── README.md

```

---

# 🧾 Task 1 – Linux Shell Script

### File: `sys_check.sh`

This script:
- Logs date & time
- Logs disk usage
- Logs current user
- Creates `deploy_app` directory if not exists
- Moves log file into folder

### Commands used
```

date
df -h
whoami

```

Make executable:
```

chmod +x sys_check.sh
./sys_check.sh

```

---

# 🐍 Task 2 – Flask Application

### File: `main.py`

Routes:

| Route | Description |
|------|------------|
/ | Dashboard UI |
/analyze | Returns system metrics JSON |

---

# 🧠 System Metrics Logic

## CPU Usage
Reads from:
```

/proc/stat

```

Formula:
```

CPU% = 100 × (1 − idle_delta / total_delta)

```

---

## Memory Usage
Reads from:
```

/proc/meminfo

```

Formula:
```

Memory% = (MemTotal − MemAvailable) / MemTotal × 100

```

---

## Health Score
```

score = 100 − ((CPU × 0.5) + (Memory × 0.5))

```

### Status Conditions

| Score | Status |
|------|-------|
>70 | Healthy |
40–70 | Moderate |
<40 | Critical |

---

# 🐳 Task 3 – Docker

### Dockerfile
```

FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["gunicorn","-b","0.0.0.0:8080","main:app"]

```

---

# ☁️ Task 4 – Deploy to Cloud Run

### Build Image
```

gcloud builds submit --tag gcr.io/PROJECT-ID/cloudrun-health-app

```

### Deploy
```

gcloud run deploy cloudrun-health-app 
--image gcr.io/PROJECT-ID/cloudrun-health-app 
--platform managed 
--region us-central1 
--allow-unauthenticated 
--port 8080

````

---

# 🔍 API Example

### GET `/analyze`

Returns:
```json
{
  "timestamp_ist": "2026-02-12 02:30:10 PM",
  "uptime": "120s",
  "cpu": {
    "current": 15.3,
    "highest": 40.1,
    "lowest": 2.0
  },
  "memory": "45.2%",
  "health_score": 72,
  "status": "Healthy System"
}
````

---

# 🖥️ Dashboard UI

The root route `/` provides:

* Live diagnostic button
* JSON metrics display
* Log history
* Color-based health indicator

---

# 🧪 Tech Stack

* Python
* Flask
* Gunicorn
* Docker
* Google Cloud Run
* Linux `/proc`

---

# 🎤 Presentation Summary

This project reads real-time system metrics directly from Linux `/proc` files, calculates CPU and memory usage, generates a health score, and displays it on a dashboard. The application is containerized using Docker and deployed serverlessly on Google Cloud Run.

---

# 👩‍💻 Author

Pragati Singh

```

---

## 📌 After creating README
Run:

```

git add README.md
git commit -m "added readme"
git push

```

---

## Want a better one?
I can generate:

- 🔥 Teacher-impress README
- 📊 With diagrams
- 🎤 Viva explanation README
- 🏆 Fancy GitHub README with badges

Say:
```

make premium readme

```
::contentReference[oaicite:0]{index=0}
```
