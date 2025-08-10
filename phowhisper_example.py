#!/usr/bin/env python3
"""
PhoWhisper - Vietnamese Speech Recognition Example

This script demonstrates how to use PhoWhisper models for Vietnamese ASR.
Available models: tiny, base, small, medium, large
"""

from transformers import pipeline
import sys
import os

def transcribe_audio(audio_path, model_size="small"):
    """
    Transcribe Vietnamese audio using PhoWhisper
    
    Args:
        audio_path (str): Path to audio file (16kHz sampling rate)
        model_size (str): Model size - tiny, base, small, medium, large
    
    Returns:
        str: Transcribed text
    """
    model_name = f"vinai/PhoWhisper-{model_size}"
    
    print(f"Loading PhoWhisper-{model_size} model...")
    transcriber = pipeline("automatic-speech-recognition", model=model_name)
    
    print(f"Transcribing audio: {audio_path}")
    result = transcriber(audio_path)
    
    return result['text']

def main():
    if len(sys.argv) < 2:
        print("Usage: python phowhisper_example.py <audio_file> [model_size]")
        print("Model sizes: tiny, base, small, medium, large")
        print("Example: python phowhisper_example.py audio.wav small")
        return
    
    audio_file = sys.argv[1]
    model_size = sys.argv[2] if len(sys.argv) > 2 else "small"
    
    if not os.path.exists(audio_file):
        print(f"Error: Audio file '{audio_file}' not found")
        return
    
    try:
        text = transcribe_audio(audio_file, model_size)
        print("\n" + "="*50)
        print("TRANSCRIPTION RESULT:")
        print("="*50)
        print(text)
        print("="*50)
        
    except Exception as e:
        print(f"Error during transcription: {e}")

if __name__ == "__main__":
    main()