#!/bin/bash
# Share Dashboard Publicly

cd /Users/kavyapatel/.openclaw/workspace/document-dashboard

echo "🚀 Dashboard Sharing Options"
echo "=============================="
echo ""
echo "Option 1: Local Network (devices on same WiFi)"
echo "   Run: python3 -m http.server 8080"
echo "   Access: http://YOUR_MAC_IP:8080"
echo ""
echo "Option 2: Public Internet (ngrok)"
echo "   Install: brew install ngrok"
echo "   Run: ngrok http 8080"
echo "   Access: https://random-url.ngrok.io"
echo ""
echo "Option 3: Vercel/Netlify (permanent)"
echo "   Push to GitHub, deploy to Vercel"
echo ""
echo "Starting local server..."
python3 -m http.server 8080
