# Git Basics & Your First Dockerfile

A beginner-friendly Notes Web Application built using Python Flask, Git and Docker.

## Features

- Welcome message at `/`
- View notes at `/notes`
- Application health check at `/health`
- Docker container deployment
- Git version control

## Technologies Used

- Python 3.12
- Flask
- Git & GitHub
- Docker

## Run Locally

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the application:

```bash
python app.py
```

Open `http://localhost:8000`.

## Build Docker Image

```bash
docker build -t devdeploy .
```

## Run Docker Container

```bash
docker run -d --name notes-app -p 8000:8000 devdeploy
```

## Test Endpoints

| Endpoint | Description |
|---|---|
| `/` | Welcome message |
| `/notes` | Display notes |
| `/health` | Health status |

## Docker Commands

Check running containers:

```bash
docker ps
```

View application logs:

```bash
docker logs notes-app
```

Stop container:

```bash
docker stop notes-app
```

Remove container:

```bash
docker rm notes-app
```

## Author

Dinesh M

GitHub: https://github.com/Dinesh1727