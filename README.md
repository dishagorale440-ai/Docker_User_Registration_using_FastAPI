# Docker User Registration Using FastAPI

## Project Description
This project demonstrates a simple User Registration API built using FastAPI and deployed inside a Docker container.

## Technologies Used
- Python
- FastAPI
- Uvicorn
- Docker

## Features
- Display welcome message.
- Register new users.
- View all registered users.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Home page |
| POST | /register | Register a user |
| GET | /users | View all users |

## How to Run

### 1. Build Docker Image
```bash
docker build -t user-registration-api .
```

### 2. Run Docker Container
```bash
docker run -d -p 8000:8000 --name user-registration-container user-registration-api
```

### 3. Open Application
http://localhost:8000

### 4. Open API Documentation
http://localhost:8000/docs

## Author
Disha Gorale