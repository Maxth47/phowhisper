#!/usr/bin/env python3
"""
Test client for PhoWhisper API
"""

import requests
import json
import time
import sys

def test_api(audio_file, api_url="http://localhost:8000"):
    """Test the PhoWhisper API with an audio file"""
    
    print(f"🧪 Testing PhoWhisper API with {audio_file}")
    print(f"🌐 API URL: {api_url}")
    print("-" * 50)
    
    # Test health endpoint
    try:
        health_response = requests.get(f"{api_url}/health")
        if health_response.status_code == 200:
            health_data = health_response.json()
            print("✅ Health check passed")
            print(f"   Status: {health_data.get('status')}")
            print(f"   Model loaded: {health_data.get('model_loaded')}")
        else:
            print("❌ Health check failed")
            return
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to API. Make sure the server is running:")
        print("   python phowhisper_api.py")
        return
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return
    
    # Test transcription
    try:
        with open(audio_file, 'rb') as f:
            files = {'audio': (audio_file, f, 'audio/mp4')}
            
            print(f"\n📤 Uploading {audio_file}...")
            start_time = time.time()
            
            response = requests.post(f"{api_url}/transcribe", files=files)
            
            end_time = time.time()
            total_time = end_time - start_time
            
            if response.status_code == 200:
                result = response.json()
                print("✅ Transcription successful!")
                print("-" * 50)
                print("📝 TRANSCRIPTION RESULT:")
                print("-" * 50)
                print(f"Text: {result['transcription']}")
                print(f"Model: {result['model']}")
                print(f"Processing time: {result['processing_time_seconds']}s")
                print(f"Total request time: {total_time:.2f}s")
                print(f"Request ID: {result['request_id']}")
                print("-" * 50)
            else:
                print(f"❌ Transcription failed: {response.status_code}")
                print(f"Error: {response.text}")
                
    except FileNotFoundError:
        print(f"❌ Audio file not found: {audio_file}")
    except Exception as e:
        print(f"❌ Request error: {e}")

def test_simple_api(audio_file, api_url="http://localhost:8000"):
    """Test the simple transcription endpoint"""
    
    print(f"\n🧪 Testing Simple API endpoint with {audio_file}")
    print("-" * 50)
    
    try:
        with open(audio_file, 'rb') as f:
            files = {'audio': (audio_file, f, 'audio/mp4')}
            
            response = requests.post(f"{api_url}/transcribe-simple", files=files)
            
            if response.status_code == 200:
                result = response.json()
                print("✅ Simple transcription successful!")
                print(f"📝 Text: {result['text']}")
            else:
                print(f"❌ Simple transcription failed: {response.status_code}")
                print(f"Error: {response.text}")
                
    except Exception as e:
        print(f"❌ Simple request error: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python test_api.py <audio_file>")
        print("Example: python test_api.py test.m4a")
        sys.exit(1)
    
    audio_file = sys.argv[1]
    api_url = sys.argv[2] if len(sys.argv) > 2 else "http://localhost:8000"
    
    # Test both endpoints
    test_api(audio_file, api_url)
    test_simple_api(audio_file, api_url)