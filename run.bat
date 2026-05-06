@echo off
echo ================================
echo   CodeAlpha Gemini Chatbot
echo ================================
echo.
echo Installing dependencies...
pip install -r requirements.txt
echo.
echo Starting server...
echo Open your browser at: http://127.0.0.1:5000
echo Press Ctrl+C to stop the server.
echo.
python app.py
pause
