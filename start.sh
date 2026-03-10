#!/bin/bash
# Start Document Dashboard Server

cd /Users/kavyapatel/.openclaw/workspace/document-dashboard

echo "🚀 Starting Document Dashboard..."
echo "📊 Open: http://localhost:5001"
echo "📁 Database: $(pwd)/documents.db"
echo ""

python3 server.py
