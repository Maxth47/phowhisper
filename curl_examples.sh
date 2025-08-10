#!/bin/bash
# PhoWhisper API - cURL Examples

echo "🌐 PhoWhisper API - cURL Examples"
echo "=================================="

API_URL="http://localhost:8000"

echo ""
echo "1️⃣ Health Check:"
echo "curl $API_URL/health"
curl -X GET "$API_URL/health" | jq

echo ""
echo ""
echo "2️⃣ Root endpoint:"
echo "curl $API_URL/"
curl -X GET "$API_URL/" | jq

echo ""
echo ""
echo "3️⃣ Transcribe audio (detailed response):"
echo "curl -X POST -F 'audio=@test.m4a' $API_URL/transcribe"
if [ -f "test.m4a" ]; then
    curl -X POST -F "audio=@test.m4a" "$API_URL/transcribe" | jq
else
    echo "❌ test.m4a not found. Replace with your audio file."
fi

echo ""
echo ""
echo "4️⃣ Simple transcription (text only):"
echo "curl -X POST -F 'audio=@test.m4a' $API_URL/transcribe-simple"
if [ -f "test.m4a" ]; then
    curl -X POST -F "audio=@test.m4a" "$API_URL/transcribe-simple" | jq
else
    echo "❌ test.m4a not found. Replace with your audio file."
fi

echo ""
echo ""
echo "💡 Tips:"
echo "- Replace 'test.m4a' with your audio file"
echo "- Supported formats: WAV, MP3, M4A, FLAC, OGG, WEBM"
echo "- Maximum file size: 50MB"
echo "- Install jq for pretty JSON: brew install jq"