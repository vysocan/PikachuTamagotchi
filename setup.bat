@echo off
echo 🎮 Pikachu Tamagotchi - Setup Script
echo ====================================

REM Check Python
python --version
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Python not found! Please install Python 3.8 or higher.
    exit /b 1
)

REM Create virtual environment
echo.
echo 📦 Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo ⚡ Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo.
echo 📥 Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

REM Create .env file if it doesn't exist
if not exist .env (
    echo.
    echo ⚙️  Creating .env file...
    (
        echo SECRET_KEY=your-secret-key-change-this-in-production
        echo DATABASE_URL=sqlite:///pikachu.db
        echo FLASK_ENV=development
        echo FLASK_DEBUG=True
    ) > .env
    echo ✓ .env file created
) else (
    echo.
    echo ℹ️  .env file already exists
)

REM Initialize database
echo.
echo 🗄️  Initializing database...
python -c "from app import create_app, db; app = create_app(); app.app_context().push(); db.create_all(); print('✓ Database initialized')"

echo.
echo ✅ Setup complete!
echo.
echo To start the application:
echo   1. Activate virtual environment: venv\Scripts\activate
echo   2. Run the app: python run.py
echo   3. Open browser: http://localhost:5000
echo.
echo To run tests:
echo   pytest
echo.
echo Happy gaming! ⚡💖
pause
