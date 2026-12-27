from fastapi.testclient import TestClient

from main import app
client = TestClient(app)

def login_test():
    login_data={
        "email":"asdfsdfsd",
        "password":"sdfsadf"
    }
    response = client.post("/auth/login",json=login_data)
    assert response.status_code==400