import os
import uvicorn
from fm1_controller.api.app import create_app

app = create_app()

if __name__ == "__main__":
    uvicorn.run(app, host=os.getenv("FM1_HOST", "127.0.0.1"), port=8000)
