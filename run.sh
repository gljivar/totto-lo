#!/bin/bash

# Polish Lotto Analyzer - Run Script

echo "🎰 Polish Lotto Analyzer"
echo "======================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "✅ Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📚 Installing dependencies..."
pip install -r requirements.txt -q

# Run the application
echo ""
echo "🚀 Starting Flask application on http://localhost:5000"
echo "Press CTRL+C to stop the server"
echo ""

python app.py
