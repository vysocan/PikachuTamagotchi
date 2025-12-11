#!/bin/bash

echo "🎮 Pikachu Tamagotchi - Setup Script"
echo "===================================="

# Check Python version
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python version: $python_version"

# Create virtual environment
echo ""
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "⚡ Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo ""
echo "📥 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo ""
    echo "⚙️  Creating .env file..."
    cat > .env << EOL
SECRET_KEY=$(python3 -c 'import secrets; print(secrets.token_hex(32))')
DATABASE_URL=sqlite:///pikachu.db
FLASK_ENV=development
FLASK_DEBUG=True
EOL
    echo "✓ .env file created with random SECRET_KEY"
else
    echo ""
    echo "ℹ️  .env file already exists"
fi

# Initialize database
echo ""
echo "🗄️  Initializing database..."
python3 << END
from app import create_app, db
app = create_app()
with app.app_context():
    db.create_all()
    print("✓ Database initialized")
END

echo ""
echo "✅ Setup complete!"
echo ""
echo "To start the application:"
echo "  1. Activate virtual environment: source venv/bin/activate"
echo "  2. Run the app: python run.py"
echo "  3. Open browser: http://localhost:5000"
echo ""
echo "To run tests:"
echo "  pytest"
echo ""
echo "Happy gaming! ⚡💖"
