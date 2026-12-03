from fastapi import FastAPI

app = FastAPI()

users = []

@app.get("/")
def home():
    return {"message": "Welcome to User Registration API"}

@app.post("/register")
def register_user(name: str, email: str):
    user = {
        "name": name,
        "email": email
    }

    users.append(user)

    return {
        "message": "User registered successfully",
        "user": user
    }

@app.get("/users")
def get_users():
    return {"users": users}