from dataclasses import asdict
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fm1_controller.devices.fm1 import SimulatedFM1
from fm1_controller.devices.firmwares import sloop, grimm

def create_app() -> FastAPI:
    app = FastAPI(title="FM1 Controller", version="0.1.0")
    devices = {d.device_id: d for d in [
        SimulatedFM1("fm1-1", sloop.NAME),
        SimulatedFM1("fm1-2", grimm.NAME),
    ]}

    @app.get("/api/devices")
    def list_devices():
        return [asdict(d) for d in devices.values()]

    @app.post("/api/devices/{device_id}/transport/{action}")
    def transport(device_id: str, action: str):
        if device_id not in devices or action not in ("start", "stop"):
            raise HTTPException(404, "Unknown device or action")
        devices[device_id].transport(action == "start")
        return asdict(devices[device_id])

    web = Path(__file__).resolve().parents[3] / "web"
    if web.is_dir():
        app.mount("/", StaticFiles(directory=web, html=True), name="web")
    return app
