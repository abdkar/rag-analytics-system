#!/bin/bash

# Script to setup and run FastAPI with ngrok tunnel

echo "🔧 Setting up ngrok tunnel for FastAPI..."

# Step 1: Kill any existing ngrok processes
echo "📋 Checking for existing ngrok sessions..."
pkill -f ngrok 2>/dev/null || true
sleep 2

# Step 2: Check if FastAPI is running on port 8000
if lsof -Pi :8000 -sTCP:LISTEN -t >/dev/null ; then
    echo "✅ FastAPI is running on port 8000"
else
    echo "❌ FastAPI is not running. Starting it..."
    cd /home/amir/Ass_read/APP
    /home/amir/Ass_read/.venv/bin/python run_local.py &
    FASTAPI_PID=$!
    echo "🚀 FastAPI started with PID: $FASTAPI_PID"
    sleep 3
fi

# Step 3: Start ngrok tunnel
echo "🌐 Starting ngrok tunnel..."
ngrok http 8000 --log=stdout | tee ngrok.log &
NGROK_PID=$!

# Step 4: Wait for ngrok to establish connection and get URL
echo "⏳ Waiting for ngrok to establish connection..."
sleep 5

# Try to get the public URL
PUBLIC_URL=""
for i in {1..10}; do
    PUBLIC_URL=$(curl -s http://localhost:4040/api/tunnels | python3 -c "import json,sys; data=json.load(sys.stdin); print(data['tunnels'][0]['public_url']) if data['tunnels'] else exit(1)" 2>/dev/null)
    if [ ! -z "$PUBLIC_URL" ]; then
        break
    fi
    echo "🔄 Attempt $i: Waiting for ngrok tunnel..."
    sleep 2
done

if [ ! -z "$PUBLIC_URL" ]; then
    echo "🎉 SUCCESS! Your FastAPI app is now accessible at:"
    echo "🌍 Public URL: $PUBLIC_URL"
    echo "🏠 Local URL: http://localhost:8000"
    echo "📚 API Docs: $PUBLIC_URL/docs"
    echo ""
    echo "🔗 Test the API:"
    echo "curl -X POST \"$PUBLIC_URL/query\" -H \"Content-Type: application/json\" -d '{\"question\": \"What is the total turnover?\", \"persona\": \"analyst\"}'"
    echo ""
    echo "Press Ctrl+C to stop both FastAPI and ngrok"
    wait
else
    echo "❌ Failed to establish ngrok tunnel. Check the logs:"
    echo "Check: https://dashboard.ngrok.com/agents"
    echo "You might have another ngrok session running elsewhere."
fi
