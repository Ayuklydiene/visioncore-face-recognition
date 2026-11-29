# VisionCore — Face Recognition & Biometric Inference Console

A high-fidelity, enterprise-grade web application to test your deployed Ultralytics face recognition model.

## Features
- **Design Aesthetic**: Deep Obsidian Slate (`#090D14`) with Precision Cyan (`#00D2FF`) HUD bounding boxes & typography.
- **Drag & Drop / File Upload**: Supports JPG, PNG, and WebP images.
- **Webcam Support**: Live capture directly from your browser.
- **HUD Canvas Overlays**: Renders bounding boxes, precision bracket corners, identity labels, and percentage confidence badges.
- **Inference Telemetry**: Real-time stats showing round-trip latency, Ultralytics GPU inference time, and total detected faces.
- **Payload Inspector**: Collapsible JSON tree showing raw responses from the Cloud Run endpoint.

---

## How to Run

1. Open PowerShell or Terminal in this folder:
   ```powershell
   cd C:\Users\arrey\.gemini\antigravity\scratch\face-recognition-app
   ```

2. Run the application:
   ```powershell
   C:\Users\arrey\AppData\Local\Python\bin\python.exe server.py
   ```
   *(or simply `python server.py`)*

3. Open your browser and navigate to:
   [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## Configuration

Your Ultralytics deployment settings are pre-configured inside `server.py`:
- **Endpoint**: `https://predict-6b0b6a26e3a7748fae859bbf-dproatj77a-nw.a.run.app`
- **Model Task**: `detect` (Ayuk-Face v8)
- **API Key**: Configured with `x-api-key` header
