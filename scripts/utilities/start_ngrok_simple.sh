#!/bin/bash

echo "🚀 Starting FastAPI with ngrok tunnel..."
echo "============================================"

# Navigate to the APP directory
cd /home/amir/Ass_read/APP

# Step 1: Start FastAPI in the background
echo "📱 Step 1: Starting FastAPI server..."
/home/amir/Ass_read/.venv/bin/python standalone_enhanced_api.py &
FASTAPI_PID=$!
echo "✅ FastAPI started with PID: $FASTAPI_PID"

# Wait for FastAPI to fully start
echo "⏳ Waiting for FastAPI to start..."
sleep 5

# Step 2: Check if FastAPI is running
if curl -s http://localhost:8000/ > /dev/null; then
    echo "✅ FastAPI is running successfully on port 8000"
else
    echo "❌ FastAPI failed to start"
    exit 1
fi

# Step 3: Start ngrok tunnel
echo "🌐 Step 2: Starting ngrok tunnel..."
ngrok http 8000 &
NGROK_PID=$!

echo "⏳ Waiting for ngrok to establish tunnel..."
sleep 8

# Step 4: Get the public URL
echo "📋 Step 3: Getting public URL..."
for i in {1..15}; do
    PUBLIC_URL=$(curl -s http://localhost:4040/api/tunnels 2>/dev/null | python3 -c "
import json, sys
try:
    data = json.load(sys.stdin)
    if 'tunnels' in data and len(data['tunnels']) > 0:
        print(data['tunnels'][0]['public_url'])
    else:
        print('')
except:
    print('')
" 2>/dev/null)
    
    if [ ! -z "$PUBLIC_URL" ] && [ "$PUBLIC_URL" != "" ]; then
        break
    fi
    echo "🔄 Attempt $i/15: Waiting for ngrok tunnel..."
    sleep 2
done

# Step 5: Display results
echo ""
echo "🎉 SUCCESS! Your FastAPI app is now running!"
echo "============================================"
echo "🌍 Public URL: $PUBLIC_URL"
echo "🏠 Local URL: http://localhost:8000"
echo "📚 API Documentation: $PUBLIC_URL/docs"
echo "🔧 ngrok Web Interface: http://localhost:4040"
echo ""
echo "🧪 Test your API:"
echo "curl -X GET \"$PUBLIC_URL/\""
echo ""
echo "🎭 Test with Product Owner persona (technical focus):"
echo "curl -X POST \"$PUBLIC_URL/query\" \\"
echo "  -H \"Content-Type: application/json\" \\"
echo "  -d '{\"question\": \"What are our quality standards?\", \"persona\": \"product_owner\"}'"
echo ""
echo "📈 Test with Marketing persona (business focus):"
echo "curl -X POST \"$PUBLIC_URL/query\" \\"
echo "  -H \"Content-Type: application/json\" \\"
echo "  -d '{\"question\": \"What are our quality standards?\", \"persona\": \"marketing\"}'"
echo ""
echo "📊 Test Analytics query:"
echo "curl -X POST \"$PUBLIC_URL/query\" \\"
echo "  -H \"Content-Type: application/json\" \\"
echo "  -d '{\"question\": \"What is the total turnover?\", \"persona\": \"analyst\"}'"
echo ""
echo "🎯 Supported personas: product_owner, marketing, analyst, user"
echo "🛑 Press Ctrl+C to stop both services"
echo "============================================"

# Keep script running and wait for user to stop
trap "echo '🛑 Stopping services...'; kill $FASTAPI_PID $NGROK_PID 2>/dev/null; exit 0" INT TERM

# Wait for processes to finish or user interrupt
wait
