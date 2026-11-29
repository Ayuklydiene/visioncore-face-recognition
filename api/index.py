import os
import time
import requests
from starlette.applications import Starlette
from starlette.responses import JSONResponse
from starlette.routing import Route
from starlette.middleware.cors import CORSMiddleware
from starlette.requests import Request

ENDPOINT = os.environ.get(
    "ULTRALYTICS_ENDPOINT",
    "https://predict-6b0b6a26e3a7748fae859bbf-dproatj77a-nw.a.run.app"
)
API_KEY = os.environ.get(
    "ULTRALYTICS_API_KEY",
    "ul_4727af2cdfebc59f513826f6092ccde842b530c3"
)

async def predict_handler(request: Request):
    try:
        form = await request.form()
        file_item = form.get("file")
        if not file_item:
            return JSONResponse({"error": "No file uploaded"}, status_code=400)

        contents = await file_item.read()
        filename = getattr(file_item, "filename", "upload.jpg")
        content_type = getattr(file_item, "content_type", "image/jpeg")

        start_time = time.time()
        files = {"file": (filename, contents, content_type)}
        headers = {"x-api-key": API_KEY}

        response = requests.post(ENDPOINT, headers=headers, files=files, timeout=25)
        total_time_ms = round((time.time() - start_time) * 1000, 2)

        if response.status_code == 200:
            data = response.json()
            data["client_roundtrip_ms"] = total_time_ms
            return JSONResponse(data)
        else:
            return JSONResponse({
                "error": f"Model server returned status {response.status_code}",
                "details": response.text
            }, status_code=response.status_code)

    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)

async def health_handler(request: Request):
    return JSONResponse({"status": "ok", "target_endpoint": ENDPOINT})

routes = [
    Route("/api/predict", predict_handler, methods=["POST"]),
    Route("/api/health", health_handler, methods=["GET"])
]

app = Starlette(routes=routes)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)
