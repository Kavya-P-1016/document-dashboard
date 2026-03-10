#!/usr/bin/env python3
"""
Document & Expiry Dashboard - Minimal Flask Server
Serves document data from SQLite database
"""

from flask import Flask, jsonify, send_file, make_response
import sqlite3
import json
from datetime import datetime, timedelta
import os

app = Flask(__name__)

# Simple CORS for local dashboard
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type')
    return response

DB_PATH = os.path.join(os.path.dirname(__file__), 'documents.db')

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def calculate_status(expiry_date_str):
    """Calculate status based on days to expiry"""
    if not expiry_date_str:
        return "Unknown", -1
    
    try:
        expiry = datetime.strptime(expiry_date_str, "%Y-%m-%d")
        today = datetime.now()
        days_left = (expiry - today).days
        
        if days_left < 0:
            return "Expired", days_left
        elif days_left <= 7:
            return "Urgent", days_left
        elif days_left <= 30:
            return "Expiring Soon", days_left
        else:
            return "Active", days_left
    except:
        return "Unknown", -1

@app.route('/api/documents', methods=['GET'])
def get_documents():
    """Get all documents with calculated status"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM documents ORDER BY expiry_date ASC')
    rows = cursor.fetchall()
    conn.close()
    
    documents = []
    for row in rows:
        doc = dict(row)
        status, days = calculate_status(doc['expiry_date'])
        doc['days_to_expiry'] = days
        doc['status'] = status
        documents.append(doc)
    
    return jsonify(documents)

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get dashboard statistics"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM documents')
    rows = cursor.fetchall()
    conn.close()
    
    total = len(rows)
    expiring_30 = 0
    urgent = 0
    expired = 0
    total_premium = 0
    
    for row in rows:
        status, days = calculate_status(row['expiry_date'])
        if status == "Expired":
            expired += 1
        elif status == "Urgent":
            urgent += 1
        elif status == "Expiring Soon":
            expiring_30 += 1
        
        if row['premium_amount']:
            total_premium += row['premium_amount']
    
    return jsonify({
        'total': total,
        'expiring_30_days': expiring_30,
        'urgent': urgent,
        'expired': expired,
        'total_annual_premium': total_premium,
        'monthly_equivalent': round(total_premium / 12, 2)
    })

@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Get documents grouped by category"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT DISTINCT category FROM documents ORDER BY category')
    rows = cursor.fetchall()
    conn.close()
    
    categories = [row['category'] for row in rows]
    return jsonify(categories)

@app.route('/api/category/<category>', methods=['GET'])
def get_category_docs(category):
    """Get documents for a specific category"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM documents WHERE category = ? ORDER BY expiry_date ASC', (category,))
    rows = cursor.fetchall()
    conn.close()
    
    documents = []
    for row in rows:
        doc = dict(row)
        status, days = calculate_status(doc['expiry_date'])
        doc['days_to_expiry'] = days
        doc['status'] = status
        documents.append(doc)
    
    return jsonify(documents)

@app.route('/api/timeline', methods=['GET'])
def get_timeline():
    """Get chronological timeline of expirations"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM documents WHERE expiry_date IS NOT NULL ORDER BY expiry_date ASC')
    rows = cursor.fetchall()
    conn.close()
    
    timeline = []
    for row in rows:
        doc = dict(row)
        status, days = calculate_status(doc['expiry_date'])
        doc['days_to_expiry'] = days
        doc['status'] = status
        timeline.append(doc)
    
    return jsonify(timeline)

@app.route('/api/pdf/<doc_id>', methods=['GET'])
def get_pdf(doc_id):
    """Serve PDF file for download"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT document_path, name FROM documents WHERE id = ?', (doc_id,))
    row = cursor.fetchone()
    conn.close()
    
    if not row or not row['document_path']:
        return jsonify({'error': 'PDF not found'}), 404
    
    pdf_path = row['document_path']
    if os.path.exists(pdf_path):
        return send_file(pdf_path, as_attachment=True, download_name=f"{row['name']}.pdf")
    else:
        return jsonify({'error': 'File not found', 'path': pdf_path}), 404

# Task Tracker routes
@app.route('/tasks', methods=['GET'])
def serve_tasks():
    return send_file(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'tasks', 'index.html'))

@app.route('/tasks/tasks.json', methods=['GET'])
def get_tasks_json():
    return send_file(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'tasks', 'tasks.json'))

@app.route('/', methods=['GET'])
def serve_dashboard():
    """Serve the dashboard HTML file"""
    return send_file(os.path.join(os.path.dirname(__file__), 'dashboard.html'))

if __name__ == '__main__':
    print("🚀 Document Dashboard Server starting...")
    print("📊 Dashboard: http://localhost:5003")
    print("📋 Tasks: http://localhost:5003/tasks")
    print("📁 Database:", DB_PATH)
    app.run(host='0.0.0.0', port=5003, debug=False)
