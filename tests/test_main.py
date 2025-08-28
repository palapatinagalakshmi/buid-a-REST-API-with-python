import json
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def register_and_login():
    email = "tester@example.com"
    password = "Passw0rd!"
    # register (ignore if exists)
    client.post("/auth/register", json={"email": email, "password": password})
    # login
    r = client.post("/auth/token", data={"username": email, "password": password}, headers={"Content-Type": "application/x-www-form-urlencoded"})
    assert r.status_code == 200
    token = r.json()["access_token"]
    return token

def test_crud_flow():
    token = register_and_login()
    headers = {"Authorization": f"Bearer {token}"}

    # create
    r = client.post("/tasks", json={"title":"Test Task","description":"desc","status":"todo"}, headers=headers)
    assert r.status_code == 201, r.text
    task = r.json()
    task_id = task["id"]

    # list
    r = client.get("/tasks?limit=5", headers=headers)
    assert r.status_code == 200
    assert any(t["id"] == task_id for t in r.json())

    # update
    r = client.put(f"/tasks/{task_id}", json={"title":"Updated","description":"d2","status":"in_progress"}, headers=headers)
    assert r.status_code == 200
    assert r.json()["title"] == "Updated"

    # patch
    r = client.patch(f"/tasks/{task_id}", json={"status":"done"}, headers=headers)
    assert r.status_code == 200
    assert r.json()["status"] == "done"

    # get
    r = client.get(f"/tasks/{task_id}", headers=headers)
    assert r.status_code == 200

    # delete
    r = client.delete(f"/tasks/{task_id}", headers=headers)
    assert r.status_code == 204

    # 404 now
    r = client.get(f"/tasks/{task_id}", headers=headers)
    assert r.status_code == 404
