# Document & Expiry Dashboard

Personal document management tool that tracks insurance policies, vehicle documents, and compliance records with proactive expiry alerts.

## Quick Start

```bash
# Start the dashboard server
cd /Users/kavyapatel/.openclaw/workspace/document-dashboard
python3 server.py
```

Then open: **http://localhost:5001**

## Features

### 5 Views

1. **Overview** - All documents in a card grid with status badges
2. **Expiring Soon** - Filtered view of items expiring within 30 days
3. **By Category** - Tabbed view grouped by document category
4. **Timeline** - Chronological list of upcoming expirations by month
5. **Premium Tracker** - Total annual cost, monthly equivalent, breakdown by category

### Status Colors

- 🟢 **Active** - 30+ days to expiry
- 🟡 **Expiring Soon** - 7–30 days
- 🔴 **Urgent** - 0–7 days
- ⚫ **Expired** - Past expiry date

### Auto-Calculations

- Days to expiry recalculated on every load
- Status auto-assigned based on days remaining
- Persistent alert banner for urgent/expired items

## Your Documents (Seeded)

| Document | Category | Expiry | Days Left | Status |
|----------|----------|--------|-----------|--------|
| Suzuki Access Insurance | Vehicle | Mar 11, 2026 | 1-2 days | 🔴 Urgent |
| Mercedes GLC Insurance | Vehicle | Oct 19, 2026 | 223 days | 🟢 Active |
| VW Virtus OD Insurance | Vehicle | Nov 23, 2026 | 258 days | 🟢 Active |
| Family Health Insurance | Insurance | Jan 18, 2027 | 314 days | 🟢 Active |
| Maruti Swift Insurance | Vehicle | Jan 25, 2027 | 321 days | 🟢 Active |
| Ather 450X Insurance | Vehicle | Feb 12, 2027 | 339 days | 🟢 Active |
| VW Virtus TP Insurance | Vehicle | Nov 23, 2028 | 989 days | 🟢 Active |

**Total Annual Premium:** ₹1,49,909  
**Monthly Equivalent:** ₹12,492

## File Structure

```
document-dashboard/
├── server.py          # Flask API server
├── dashboard.html     # Single-file dashboard UI
├── init_db.py         # Database initialization script
├── documents.db       # SQLite database (auto-created)
└── README.md          # This file
```

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /api/documents` | All documents with calculated status |
| `GET /api/stats` | Dashboard statistics |
| `GET /api/categories` | List of document categories |
| `GET /api/category/<name>` | Documents in a category |
| `GET /api/timeline` | Chronological expiry timeline |

## Adding New Documents

Edit `init_db.py` and add to the `documents` list:

```python
{
    'id': 'unique_id',
    'category': 'Insurance | Vehicle | Medical | etc',
    'name': 'Document Name',
    'policy_number': 'POLICY123',
    'provider': 'Company Name',
    'issue_date': '2026-01-01',
    'expiry_date': '2027-01-01',
    'document_path': '/path/to/pdf',
    'renewal_url': 'https://renewal-link.com',
    'premium_amount': 10000.0,
    'premium_frequency': 'Annual',
    'notes': 'Additional notes'
}
```

Then run: `python3 init_db.py`

## Telegram Integration (Coming Soon)

Daily digest at 9 AM with:
- All Urgent items (0–7 days)
- All Expiring Soon items (7–30 days)

Manual command: `/documents` or `/expiry-check`

---

**Built for:** Kavya Patel  
**Location:** `/Users/kavyapatel/.openclaw/workspace/document-dashboard`
