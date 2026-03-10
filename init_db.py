#!/usr/bin/env python3
"""
Initialize SQLite database with document schema and seed data from PDFs
"""

import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), 'documents.db')

def create_schema():
    """Create database schema"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS documents (
            id TEXT PRIMARY KEY,
            category TEXT NOT NULL,
            name TEXT NOT NULL,
            policy_number TEXT,
            provider TEXT,
            issue_date DATE,
            expiry_date DATE,
            days_to_expiry INTEGER,
            status TEXT,
            document_path TEXT,
            renewal_url TEXT,
            premium_amount REAL,
            premium_frequency TEXT,
            notes TEXT,
            last_updated DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✅ Database schema created")

def seed_data():
    """Seed database with data from uploaded PDFs"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Data extracted from the 7 PDFs
    documents = [
        {
            'id': 'car_insurance_vw_virtus_2025',
            'category': 'Vehicle',
            'name': 'Car Insurance – Volkswagen Virtus (HDFC ERGO)',
            'policy_number': '2302207923837500000',
            'provider': 'HDFC ERGO General Insurance',
            'issue_date': '2025-11-25',
            'expiry_date': '2026-11-23',  # OD cover expires
            'document_path': '/Users/kavyapatel/.openclaw/media/inbound/2302207923837500000_20251125_011312.pdf',
            'renewal_url': 'https://www.hdfcergo.com',
            'premium_amount': 30240.0,
            'premium_frequency': 'Annual',
            'notes': 'Volkswagen Virtus GT Line 1.0 TSI AT | GJ-01-XE-0858 | IDV: ₹13,97,000 | Add-ons: Zero Dep, Engine Protect, NCB Protect, Return to Invoice'
        },
        {
            'id': 'car_insurance_vw_tp_2025',
            'category': 'Vehicle',
            'name': 'Car TP Insurance – Volkswagen Virtus (HDFC ERGO)',
            'policy_number': '2302207923837500000',
            'provider': 'HDFC ERGO General Insurance',
            'issue_date': '2025-11-25',
            'expiry_date': '2028-11-23',  # 3-year TP
            'document_path': '/Users/kavyapatel/.openclaw/media/inbound/2302207923837500000_20251125_011312.pdf',
            'renewal_url': 'https://www.hdfcergo.com',
            'premium_amount': 0.0,  # Bundled
            'premium_frequency': '3-Year',
            'notes': 'Third Party Liability cover valid until Nov 2028'
        },
        {
            'id': 'health_insurance_family_2026',
            'category': 'Insurance',
            'name': 'Family Health Insurance – Oriental (Happy Family Floater)',
            'policy_number': '141600/48/2026/19538',
            'provider': 'The Oriental Insurance Company',
            'issue_date': '2026-01-16',
            'expiry_date': '2027-01-18',
            'document_path': '/Users/kavyapatel/.openclaw/media/inbound/policy_document_141600-48-2026-19538.pdf',
            'renewal_url': 'https://orientalinsurance.org.in',
            'premium_amount': 27708.0,
            'premium_frequency': 'Annual',
            'notes': 'Family Floater ₹6,00,000 | Members: Abhishek (50), Avani (49), Krish (21), Kavya (18) | TPA: MedSave'
        },
        {
            'id': 'bike_insurance_suzuki_2026',
            'category': 'Vehicle',
            'name': 'Two Wheeler Insurance – Suzuki Access (Bajaj Allianz)',
            'policy_number': '12-1806-0002677891-03',
            'provider': 'Bajaj Allianz General Insurance',
            'issue_date': '2025-03-11',
            'expiry_date': '2026-03-11',  # RENEWAL DUE!
            'document_path': '/Users/kavyapatel/.openclaw/media/inbound/I27-02-25-086005.pdf',
            'renewal_url': 'https://www.bajajgeneralinsurance.com',
            'premium_amount': 842.0,
            'premium_frequency': 'Annual',
            'notes': 'Suzuki Access 125 | GJ-01-MK-1016 | Renewal due March 11, 2026'
        },
        {
            'id': 'car_insurance_maruti_2026',
            'category': 'Vehicle',
            'name': 'Car Insurance – Maruti Swift (Zuno)',
            'policy_number': '900927333',
            'provider': 'Zuno General Insurance (Edelweiss)',
            'issue_date': '2026-01-17',
            'expiry_date': '2027-01-25',
            'document_path': '/Users/kavyapatel/.openclaw/media/inbound/P17-01-26-028.pdf',
            'renewal_url': 'https://www.hizuno.com',
            'premium_amount': 11712.0,
            'premium_frequency': 'Annual',
            'notes': 'Maruti Swift ZXI AMT | GJ-01-HZ-4698 | IDV: ₹3,12,959 | Add-ons: Zero Dep, Engine Protect, RSA, Key Protect'
        },
        {
            'id': 'bike_insurance_ather_2026',
            'category': 'Vehicle',
            'name': 'Two Wheeler Insurance – Ather 450X (TATA AIG)',
            'policy_number': '61703004910000',
            'provider': 'TATA AIG General Insurance',
            'issue_date': '2026-02-13',
            'expiry_date': '2027-02-12',
            'document_path': '/Users/kavyapatel/.openclaw/media/inbound/GJ-01-XE-0858.pdf',
            'renewal_url': 'https://www.tataaig.com',
            'premium_amount': 1178.0,
            'premium_frequency': 'Annual',
            'notes': 'Ather 450X Electric | GJ-01-XE-0858 | IDV: ₹1,12,406 | Standalone OD (TP with Go Digit until 2028)'
        },
        {
            'id': 'car_insurance_mercedes_2025',
            'category': 'Vehicle',
            'name': 'Car Insurance – Mercedes GLC 300 (TATA AIG)',
            'policy_number': '6203602331',
            'provider': 'TATA AIG General Insurance',
            'issue_date': '2025-10-20',
            'expiry_date': '2026-10-19',
            'document_path': '/Users/kavyapatel/.openclaw/media/inbound/P18-10-25-092.pdf',
            'renewal_url': 'https://www.tataaig.com',
            'premium_amount': 78229.0,
            'premium_frequency': 'Annual',
            'notes': 'Mercedes-Benz GLC 300 | GJ-01-HY-0520 | IDV: ₹24,65,250 | Owner: Sandeep Dave'
        }
    ]
    
    # Insert documents
    for doc in documents:
        cursor.execute('''
            INSERT OR REPLACE INTO documents 
            (id, category, name, policy_number, provider, issue_date, expiry_date, 
             document_path, renewal_url, premium_amount, premium_frequency, notes, last_updated)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            doc['id'], doc['category'], doc['name'], doc['policy_number'],
            doc['provider'], doc['issue_date'], doc['expiry_date'],
            doc['document_path'], doc['renewal_url'], doc['premium_amount'],
            doc['premium_frequency'], doc['notes'], datetime.now().isoformat()
        ))
    
    conn.commit()
    conn.close()
    print(f"✅ Seeded {len(documents)} documents")

if __name__ == '__main__':
    print("🔧 Initializing Document Dashboard Database...")
    create_schema()
    seed_data()
    print("✅ Database ready!")
    print(f"📁 Location: {DB_PATH}")
