#!/bin/bash
# PhoWhisper API Startup Script

echo "🚀 Starting PhoWhisper API Server"
echo "=================================="

# Activate virtual environment
echo "📦 Activating virtual environment..."
source venv/bin/activate

echo "🔧 Environment ready!"
echo "📍 API will be available at: http://localhost:8000"
echo "📚 API documentation: http://localhost:8000/docs"
echo "🔍 Health check: http://localhost:8000/health"
echo ""
echo "⚠️  Note: First request may be slower due to model loading"
echo "💡 Press Ctrl+C to stop the server"
echo ""

# Start the API server
python phowhisper_api.py