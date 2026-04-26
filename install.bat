@echo off
echo Starting easy installation for Image Tampering Detection Project...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed or not in PATH. Please install Python 3.10+.
    pause
    exit /b
)
echo Installing requirements...
pip install -r requirements.txt
echo.
echo Installation complete! To run the UI, type: streamlit run app.py
pause
