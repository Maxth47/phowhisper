#!/usr/bin/env python3
"""
Direct PhoWhisper transcription using librosa for audio loading
"""

from transformers import WhisperProcessor, WhisperForConditionalGeneration
import librosa
import torch
import sys
import os

def transcribe_audio_direct(audio_path, model_size="small"):
    """
    Transcribe audio using librosa to load audio directly
    """
    model_name = f"vinai/PhoWhisper-{model_size}"
    
    print(f"Loading {model_name}...")
    processor = WhisperProcessor.from_pretrained(model_name)
    model = WhisperForConditionalGeneration.from_pretrained(model_name)
    
    print(f"Loading audio: {audio_path}")
    # Load audio using librosa
    audio, sr = librosa.load(audio_path, sr=16000)  # Whisper expects 16kHz
    
    print("Processing audio...")
    # Process the audio
    input_features = processor(audio, sampling_rate=16000, return_tensors="pt").input_features
    
    print("Generating transcription...")
    # Generate transcription
    with torch.no_grad():
        predicted_ids = model.generate(input_features)
    
    # Decode the transcription
    transcription = processor.batch_decode(predicted_ids, skip_special_tokens=True)[0]
    
    return transcription

def main():
    if len(sys.argv) < 2:
        print("Usage: python transcribe_direct.py <audio_file> [model_size]")
        print("Model sizes: tiny, base, small, medium, large")
        return
    
    audio_file = sys.argv[1]
    model_size = sys.argv[2] if len(sys.argv) > 2 else "small"
    
    if not os.path.exists(audio_file):
        print(f"Error: Audio file '{audio_file}' not found")
        return
    
    try:
        text = transcribe_audio_direct(audio_file, model_size)
        print("\n" + "="*50)
        print("TRANSCRIPTION RESULT:")
        print("="*50)
        print(text)
        print("="*50)
        
    except Exception as e:
        print(f"Error during transcription: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()