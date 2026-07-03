#!/bin/bash
echo "Starting Backend in the background..."
./start-backend.sh &
BACKEND_PID=$!

echo "Starting Frontend..."
./start-frontend.sh

# If frontend is closed, kill backend
kill $BACKEND_PID
