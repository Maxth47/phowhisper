#!/usr/bin/env python3
"""
Simple PhoWhisper Demo Script

Quick demo script to test PhoWhisper functionality.
This script allows testing with different model sizes and shows model performance info.
"""

from transformers import pipeline
import time

def demo_phowhisper():
    """
    Demo PhoWhisper with model information
    """
    print("🎙️  PhoWhisper - Vietnamese Speech Recognition")
    print("=" * 60)
    
    # Available models with their parameters and performance
    models = {
        "tiny": {"params": "39M", "cmv_vi": 19.05, "vivos": 10.41},
        "base": {"params": "74M", "cmv_vi": 16.19, "vivos": 8.46},
        "small": {"params": "244M", "cmv_vi": 11.08, "vivos": 6.33},
        "medium": {"params": "769M", "cmv_vi": 8.27, "vivos": 4.97},
        "large": {"params": "1.55B", "cmv_vi": 8.14, "vivos": 4.67}
    }
    
    print("Available PhoWhisper Models:")
    print("-" * 60)
    for size, info in models.items():
        print(f"{size:8} | {info['params']:6} params | CMV-Vi WER: {info['cmv_vi']:5.2f} | VIVOS WER: {info['vivos']:5.2f}")
    print("-" * 60)
    
    # Default to small model for demo
    model_size = "small"
    model_name = f"vinai/PhoWhisper-{model_size}"
    
    print(f"\nLoading PhoWhisper-{model_size} model...")
    start_time = time.time()
    
    try:
        transcriber = pipeline("automatic-speech-recognition", model=model_name)
        load_time = time.time() - start_time
        print(f"✅ Model loaded successfully in {load_time:.2f} seconds")
        
        print("\n📝 Model ready for transcription!")
        print(f"Model: {model_name}")
        print(f"Parameters: {models[model_size]['params']}")
        
        print("\n" + "="*60)
        print("USAGE INSTRUCTIONS:")
        print("="*60)
        print("To transcribe an audio file, use:")
        print(f"python phowhisper_example.py <audio_file> {model_size}")
        print("\nExample:")
        print(f"python phowhisper_example.py vietnamese_audio.wav {model_size}")
        print("\nSupported audio formats: WAV, MP3, M4A, FLAC")
        print("Recommended: 16kHz sampling rate")
        
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        print("\nTroubleshooting:")
        print("- Check internet connection (model downloads from Hugging Face)")
        print("- Try a smaller model size first (e.g., 'tiny' or 'base')")

if __name__ == "__main__":
    demo_phowhisper()