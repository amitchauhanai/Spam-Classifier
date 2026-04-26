@echo off
REM Spam Classifier - Startup Script for Windows

echo.
echo ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
echo  Spam Classifier - Startup Script
echo ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
echo.

REM Check if virtual environment exists
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
)

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -q -r requirements.txt

REM Check if model files exist
if not exist "spam_classifier.pkl" (
    echo.
    echo [ERROR] Model files not found!
    echo Please run the Jupyter notebook to generate the model files:
    echo   jupyter notebook Project_spam_classifier.ipynb
    pause
    exit /b 1
)

echo.
echo [SUCCESS] Setup complete!
echo.
echo Starting Spam Classifier Application...
echo =======================================
echo.

REM Start API
echo Starting FastAPI server on http://127.0.0.1:8000
start cmd /k "uvicorn fastAPI:app --reload --host 127.0.0.1 --port 8000"

REM Wait for API to start
timeout /t 3 /nobreak

REM Start Streamlit
echo Starting Streamlit frontend on http://localhost:8501
call streamlit run frontend.py --server.port 8501

pause
