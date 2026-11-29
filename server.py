import os
import io
import time
import requests
from starlette.applications import Starlette
from starlette.responses import JSONResponse, HTMLResponse, FileResponse
from starlette.routing import Route, Mount
from starlette.staticfiles import StaticFiles
from starlette.middleware.cors import CORSMiddleware
from starlette.requests import Request
import uvicorn

# Config
ENDPOINT = "https://predict-6b0b6a26e3a7748fae859bbf-dproatj77a-nw.a.run.app"
API_KEY = "ul_4727af2cdfebc59f513826f6092ccde842b530c3"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")
os.makedirs(STATIC_DIR, exist_ok=True)

async def predict_api(request: Request):
    try:
        form = await request.form()
        file_item = form.get("file")
        if not file_item:
            return JSONResponse({"error": "No file uploaded"}, status_code=400)

        contents = await file_item.read()
        filename = getattr(file_item, "filename", "upload.jpg")
        content_type = getattr(file_item, "content_type", "image/jpeg")

        start_time = time.time()
        # Call Cloud Run endpoint
        files = {"file": (filename, contents, content_type)}
        headers = {"x-api-key": API_KEY}
        
        response = requests.post(ENDPOINT, headers=headers, files=files, timeout=30)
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

async def health_api(request: Request):
    return JSONResponse({"status": "ok", "target_endpoint": ENDPOINT})

async def index(request: Request):
    index_file = os.path.join(STATIC_DIR, "index.html")
    if os.path.exists(index_file):
        return FileResponse(index_file)
    return HTMLResponse("<h1>Loading UI...</h1>")

routes = [
    Route("/api/predict", predict_api, methods=["POST"]),
    Route("/api/health", health_api, methods=["GET"]),
    Route("/", index, methods=["GET"]),
    Mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
]

app = Starlette(routes=routes)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
