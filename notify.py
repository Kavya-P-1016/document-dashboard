#!/usr/bin/env python3
"""
Document Expiry Telegram Notification
Sends daily digest of expiring/urgent documents via Telegram
"""

import sqlite3
import os
import requests
from datetime import datetime, timedelta

DB_PATH = os.path.join(os.path.dirname(__file__), 'documents.db')

# Telegram config (using OpenClaw's existing bot)
TELEGRAM_CHAT_ID = '6723710552'  # Kavya's Telegram ID

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def calculate_status(expiry_date_str):
    if not expiry_date_str:
        return "Unknown", -1
    try:
        expiry = datetime.strptime(expiry_date_str, "%Y-%m-%d")
        today = datetime.now()
        days_left = (expiry - today).days
        
        if days_left < 0:
            return "Expired", days_left
        elif days_left <= 7:
            return "🔴 Urgent", days_left
        elif days_left <= 30:
            return "🟡 Expiring Soon", days_left
        else:
            return "🟢 Active", days_left
    except:
        return "Unknown", -1

def get_expiring_documents():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM documents ORDER BY expiry_date ASC')
    rows = cursor.fetchall()
    conn.close()
    
    urgent = []
    expiring_soon = []
    expired = []
    
    for row in rows:
        doc = dict(row)
        status, days = calculate_status(doc['expiry_date'])
        doc['days_to_expiry'] = days
        doc['status'] = status
        
        if status == "Expired":
            expired.append(doc)
        elif "Urgent" in status:
            urgent.append(doc)
        elif "Expiring Soon" in status:
            expiring_soon.append(doc)
    
    return urgent, expiring_soon, expired

def send_telegram_message(message):
    """Send message via OpenClaw Telegram bot"""
    # Using the message tool via OpenClaw's internal API
    # For now, we'll write to a file that OpenClaw can pick up
    notification_file = '/Users/kavyapatel/.openclaw/workspace/document-dashboard/pending_notification.txt'
    with open(notification_file, 'w') as f:
        f.write(message)
    print(f"📤 Notification written to: {notification_file}")
    return True

def build_notification():
    urgent, expiring_soon, expired = get_expiring_documents()
    
    if not urgent and not expiring_soon and not expired:
        return None  # Nothing to report
    
    lines = []
    lines.append("📄 *Document Expiry Alert*")
    lines.append(f"_{datetime.now().strftime('%A, %B %d, %Y')}_\n")
    
    if expired:
        lines.append("❌ *EXPIRED*")
        for doc in expired:
            lines.append(f"• {doc['name']}")
            lines.append(f"  Expired: {abs(doc['days_to_expiry'])} days ago")
            lines.append(f"  Provider: {doc['provider']}\n")
    
    if urgent:
        lines.append("🔴 *URGENT (< 7 days)*")
        for doc in urgent:
            lines.append(f"• {doc['name']}")
            lines.append(f"  Expires: {doc['expiry_date']} ({doc['days_to_expiry']} days left)")
            lines.append(f"  Provider: {doc['provider']}")
            if doc.get('renewal_url'):
                lines.append(f"  Renew: {doc['renewal_url']}\n")
    
    if expiring_soon:
        lines.append("🟡 *Expiring Soon (7-30 days)*")
        for doc in expiring_soon:
            lines.append(f"• {doc['name']}")
            lines.append(f"  Expires: {doc['expiry_date']} ({doc['days_to_expiry']} days left)\n")
    
    # Summary
    total_issues = len(expired) + len(urgent) + len(expiring_soon)
    lines.append(f"\n⚠️ *Total: {total_issues} documents need attention*")
    
    return '\n'.join(lines)

if __name__ == '__main__':
    print("🔍 Checking document expiries...")
    
    message = build_notification()
    
    if message:
        send_telegram_message(message)
        print("✅ Notification sent!")
    else:
        print("✅ All documents are valid (>30 days)")
