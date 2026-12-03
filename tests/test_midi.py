from fastapi.testclient import TestClient
from fm1_controller.api.app import create_app

def test_simulated_transport():
    client = TestClient(create_app())
    assert len(client.get("/api/devices").json()) == 2
    assert client.post("/api/devices/fm1-1/transport/start").json()["playing"]
    assert not client.post("/api/devices/fm1-1/transport/stop").json()["playing"]
    assert client.post("/api/devices/unknown/transport/start").status_code == 404
