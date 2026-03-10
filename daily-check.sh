#!/bin/bash
# Daily document expiry check - runs at 9 AM
cd /Users/kavyapatel/.openclaw/workspace/document-dashboard

# Run the notification script
python3 notify.py

# Read the notification if it exists
if [ -f pending_notification.txt ]; then
    NOTIFICATION=$(cat pending_notification.txt)
    # The notification will be delivered by the cron system
    # Clean up
    rm -f pending_notification.txt
fi
