@echo off
echo ========================================================
echo Starting VisionCore Biometric Testing Console...
echo Endpoint: https://predict-6b0b6a26e3a7748fae859bbf-dproatj77a-nw.a.run.app
echo ========================================================
start http://127.0.0.1:8000
C:\Users\arrey\AppData\Local\Python\bin\python.exe server.py
pause
