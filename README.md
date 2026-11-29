# VisionCore: Biometric Vision Intelligence & Inference Testbed

A web application designed for evaluating and benchmarking facial detection and recognition models deployed on Ultralytics Cloud Run inference infrastructure.

---

## Architecture Overview

The system operates on a decoupled client-server architecture designed for low-latency visual inference:

- **Frontend Interface**: Single-page application built with clean semantic HTML5, Tailwind CSS, and custom HTML5 Canvas rendering routines.
- **Backend Service**: Asynchronous Python proxy leveraging Starlette and Uvicorn, handling secure payload transmission to the Cloud Run prediction endpoint without exposing API credentials to client browsers.
- **Inference Pipeline**: Direct integration with Ultralytics Cloud Run endpoints supporting real-time bounding box extraction, confidence threshold calculation, and metric telemetry.

---

## Key Features

- **Dynamic Canvas HUD Overlays**: Custom bounding box coordinate mapping, corner-bracket targeting indicators, identity labeling, and detection confidence scoring rendered directly onto high-resolution images.
- **Inference Telemetry**: Real-time measurement and display of client round-trip latency, Ultralytics inference compute time, and total detection counts.
- **Dual Input Modes**: High-resolution image file ingestion (JPEG, PNG, WEBP) alongside client-side webcam frame capture via the MediaDevices API.
- **Payload Inspector**: Integrated JSON viewer for monitoring raw REST API response payloads and debugging model output.

---

## Directory Structure

```
face-recognition-app/
├── server.py              # Application server and prediction API proxy
├── start.bat              # Service launcher script
├── requirements.txt       # Python runtime dependencies
├── LICENSE                # Open-source license terms
├── .env.example           # Environment configuration template
├── .gitignore             # Git exclusion rules
└── static/
    └── index.html         # Frontend interface, canvas renderer, and telemetry logic
```

---

## Getting Started

### Prerequisites

- Python 3.10 or higher
- Pip package manager

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/face-recognition-app.git
   cd face-recognition-app
   ```

2. Install dependencies:
   ```bash
   pip install starlette uvicorn requests python-multipart
   ```

3. Configure environment variables (optional):
   ```bash
   cp .env.example .env
   ```

### Execution

Start the application service using the Python runtime:

```bash
python server.py
```

On Windows environments, the startup script can also be executed directly:

```cmd
start.bat
```

Once running, navigate to:

```
http://127.0.0.1:8000
```

---

## API Reference

### Health Check

- **Endpoint**: `GET /api/health`
- **Response**:
  ```json
  {
    "status": "ok",
    "target_endpoint": "https://predict-6b0b6a26e3a7748fae859bbf-dproatj77a-nw.a.run.app"
  }
  ```

### Prediction Service

- **Endpoint**: `POST /api/predict`
- **Payload**: `multipart/form-data` with parameter `file` containing the binary image payload.
- **Response**:
  ```json
  {
    "images": [
      {
        "shape": [625, 500],
        "speed": {
          "preprocess": 2.26,
          "inference": 369.10,
          "postprocess": 3.48
        },
        "results": [
          {
            "name": "Identity",
            "class": 0,
            "confidence": 0.94,
            "box": {
              "x1": 179.6,
              "y1": 138.7,
              "x2": 377.4,
              "y2": 398.3
            }
          }
        ]
      }
    ],
    "client_roundtrip_ms": 512.4
  }
  ```

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for complete terms.
