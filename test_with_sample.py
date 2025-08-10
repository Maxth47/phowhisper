#!/usr/bin/env python3
"""
Test PhoWhisper with online Vietnamese audio samples
"""

import requests
import os
from transformers import pipeline

def download_sample_audio():
    """Download a sample Vietnamese audio file for testing"""
    # Using a public Vietnamese audio sample
    sample_urls = [
        "https://www.soundjay.com/misc/sounds/bell-ringing-05.wav",  # fallback
    ]
    
    print("📥 Looking for Vietnamese audio samples online...")
    print("💡 Alternatively, you can:")
    print("   - Record yourself speaking Vietnamese")
    print("   - Use any Vietnamese audio file (WAV, MP3, etc.)")
    print("   - Convert YouTube videos to audio")
    
def create_test_instructions():
    """Create instructions for testing"""
    instructions = """
🧪 TESTING PHOWHISPER - Multiple Options:

1. WITH YOUR OWN AUDIO:
   python phowhisper_example.py your_file.wav small

2. RECORD AUDIO ON MAC:
   - Open QuickTime Player
   - File → New Audio Recording
   - Record Vietnamese speech (10-30 seconds)
   - Save as vietnamese_test.m4a
   - Run: python phowhisper_example.py vietnamese_test.m4a small

3. TEST WITH DIFFERENT MODEL SIZES:
   python phowhisper_example.py audio.wav tiny     # Fastest, lower accuracy
   python phowhisper_example.py audio.wav small    # Balanced (recommended)
   python phowhisper_example.py audio.wav large    # Best accuracy, slower

4. DOWNLOAD VIETNAMESE AUDIO:
   - Search "Vietnamese speech sample" on freesound.org
   - Use Vietnamese YouTube videos (convert to audio)
   - Vietnamese podcast clips

5. EXAMPLE VIETNAMESE PHRASES TO TEST:
   - "Xin chào, tôi tên là..."
   - "Hôm nay trời đẹp quá"
   - "Tôi đang học tiếng Việt"
   - "Cảm ơn bạn rất nhiều"
"""
    return instructions

if __name__ == "__main__":
    print(create_test_instructions())
    
    # Test model loading
    print("\n🔧 Testing model loading...")
    try:
        transcriber = pipeline("automatic-speech-recognition", model="vinai/PhoWhisper-tiny")
        print("✅ PhoWhisper-tiny loaded successfully!")
        print("🎯 Ready to transcribe Vietnamese audio files")
    except Exception as e:
        print(f"❌ Error: {e}")