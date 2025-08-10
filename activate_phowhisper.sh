#!/bin/bash
# PhoWhisper Environment Activation Script

echo "🎙️  Activating PhoWhisper Environment..."
echo "======================================"

# Activate virtual environment
source venv/bin/activate

echo "✅ Virtual environment activated"
echo "📦 Available Python packages:"
echo "   - transformers (Hugging Face)"
echo "   - torch (PyTorch)"
echo "   - librosa (Audio processing)"
echo ""
echo "🚀 Quick Start Commands:"
echo "   python run_phowhisper.py              # Demo and model info"
echo "   python phowhisper_example.py <audio>  # Transcribe audio file"
echo ""
echo "📝 Example usage:"
echo "   python phowhisper_example.py audio.wav small"
echo "   python phowhisper_example.py audio.mp3 medium"
echo ""
echo "🔧 Available model sizes: tiny, base, small, medium, large"
echo "🎯 Ready to transcribe Vietnamese speech!"