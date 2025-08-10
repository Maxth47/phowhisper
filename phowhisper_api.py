#!/usr/bin/env python3
"""
PhoWhisper API - Vietnamese Speech Recognition API
FastAPI server that accepts audio files and returns Vietnamese transcripts
"""

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from transformers import WhisperProcessor, WhisperForConditionalGeneration
import librosa
import torch
import tempfile
import os
import logging
from typing import Dict, Any
import uuid
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="PhoWhisper API",
    description="Vietnamese Speech Recognition API using PhoWhisper-Medium model",
    version="1.0.0"
)

# Global model variables (loaded once on startup)
processor = None
model = None

@app.on_event("startup")
async def load_model():
    """Load PhoWhisper-Medium model on startup"""
    global processor, model
    
    logger.info("Loading PhoWhisper-Medium model...")
    try:
        model_name = "vinai/PhoWhisper-medium"
        processor = WhisperProcessor.from_pretrained(model_name)
        model = WhisperForConditionalGeneration.from_pretrained(model_name)
        logger.info("✅ PhoWhisper-Medium model loaded successfully!")
    except Exception as e:
        logger.error(f"❌ Failed to load model: {e}")
        raise e

def transcribe_audio(audio_data: bytes, filename: str) -> str:
    """
    Transcribe audio data using PhoWhisper-Large
    
    Args:
        audio_data: Raw audio file bytes
        filename: Original filename for logging
    
    Returns:
        str: Transcribed Vietnamese text
    """
    global processor, model
    
    if processor is None or model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    # Create temporary file
    with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(filename)[1]) as temp_file:
        temp_file.write(audio_data)
        temp_path = temp_file.name
    
    try:
        # Load audio using librosa
        logger.info(f"Processing audio: {filename}")
        audio, sr = librosa.load(temp_path, sr=16000)  # Whisper expects 16kHz
        
        # Process the audio
        input_features = processor(audio, sampling_rate=16000, return_tensors="pt").input_features
        
        # Generate transcription
        logger.info("Generating transcription...")
        with torch.no_grad():
            predicted_ids = model.generate(input_features)
        
        # Decode the transcription
        transcription = processor.batch_decode(predicted_ids, skip_special_tokens=True)[0]
        
        logger.info(f"Transcription completed: {transcription[:50]}...")
        return transcription
        
    except Exception as e:
        logger.error(f"Transcription error: {e}")
        raise HTTPException(status_code=500, detail=f"Transcription failed: {str(e)}")
    
    finally:
        # Clean up temporary file
        try:
            os.unlink(temp_path)
        except:
            pass

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "PhoWhisper API is running",
        "model": "vinai/PhoWhisper-medium",
        "version": "1.0.0",
        "status": "ready" if model is not None else "loading"
    }

@app.get("/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy" if model is not None else "initializing",
        "model_loaded": model is not None,
        "timestamp": datetime.now().isoformat()
    }

@app.post("/transcribe")
async def transcribe_endpoint(audio: UploadFile = File(...)) -> Dict[str, Any]:
    """
    Transcribe Vietnamese audio to text
    
    Args:
        audio: Audio file (WAV, MP3, M4A, FLAC)
        
    Returns:
        JSON response with transcription result
    """
    # Validate file type
    allowed_extensions = {'.wav', '.mp3', '.m4a', '.flac', '.ogg', '.webm'}
    file_ext = os.path.splitext(audio.filename.lower())[1] if audio.filename else ''
    
    if file_ext not in allowed_extensions:
        raise HTTPException(
            status_code=400, 
            detail=f"Unsupported file type: {file_ext}. Supported: {', '.join(allowed_extensions)}"
        )
    
    # Check file size (limit to 50MB)
    max_size = 50 * 1024 * 1024  # 50MB
    audio_data = await audio.read()
    
    if len(audio_data) > max_size:
        raise HTTPException(
            status_code=413,
            detail=f"File too large. Maximum size: {max_size // 1024 // 1024}MB"
        )
    
    if len(audio_data) == 0:
        raise HTTPException(status_code=400, detail="Empty file uploaded")
    
    # Generate unique request ID
    request_id = str(uuid.uuid4())
    
    try:
        # Log request
        logger.info(f"Request {request_id}: Processing {audio.filename} ({len(audio_data)} bytes)")
        
        # Transcribe audio
        start_time = datetime.now()
        transcription = transcribe_audio(audio_data, audio.filename)
        end_time = datetime.now()
        processing_time = (end_time - start_time).total_seconds()
        
        # Return response
        response = {
            "request_id": request_id,
            "filename": audio.filename,
            "transcription": transcription,
            "processing_time_seconds": round(processing_time, 2),
            "model": "vinai/PhoWhisper-medium",
            "timestamp": end_time.isoformat()
        }
        
        logger.info(f"Request {request_id}: Completed in {processing_time:.2f}s")
        return response
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Request {request_id}: Unexpected error: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.post("/transcribe-simple")
async def transcribe_simple(audio: UploadFile = File(...)) -> Dict[str, str]:
    """
    Simple transcribe endpoint that returns only the text
    
    Args:
        audio: Audio file
        
    Returns:
        JSON with just the transcription text
    """
    result = await transcribe_endpoint(audio)
    return {"text": result["transcription"]}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)