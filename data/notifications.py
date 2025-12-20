import sqlite3
from datetime import datetime, timedelta
import json

class NotificationService:
    def __init__(self):
        self.init_db()
    
    def init_db(self):
        """Initialize notifications database"""
        conn = sqlite3.connect('travel_notifications.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS notifications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                type TEXT,
                title TEXT,
                message TEXT,
                data TEXT,
                is_read BOOLEAN DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS price_alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                destination TEXT,
                max_price REAL,
                is_active BOOLEAN DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def create_notification(self, user_id, notification_type, title, message, data=None):
        """Create a new notification"""
        conn = sqlite3.connect('travel_notifications.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO notifications (user_id, type, title, message, data)
            VALUES (?, ?, ?, ?, ?)
        ''', (user_id, notification_type, title, message, json.dumps(data) if data else None))
        conn.commit()
        conn.close()
    
    def get_user_notifications(self, user_id, limit=20):
        """Get notifications for a user"""
        conn = sqlite3.connect('travel_notifications.db')
        cursor = conn.cursor()
        cursor.execute('''
            SELECT id, type, title, message, data, is_read, created_at
            FROM notifications
            WHERE user_id = ?
            ORDER BY created_at DESC
            LIMIT ?
        ''', (user_id, limit))
        notifications = cursor.fetchall()
        conn.close()
        return notifications
    
    def mark_as_read(self, notification_id):
        """Mark notification as read"""
        conn = sqlite3.connect('travel_notifications.db')
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE notifications
            SET is_read = 1
            WHERE id = ?
        ''', (notification_id,))
        conn.commit()
        conn.close()
    
    def add_price_alert(self, user_id, destination, max_price):
        """Add price alert for destination"""
        conn = sqlite3.connect('travel_notifications.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO price_alerts (user_id, destination, max_price)
            VALUES (?, ?, ?)
        ''', (user_id, destination, max_price))
        conn.commit()
        conn.close()
    
    def send_weather_alert(self, user_id, destination, weather_info):
        """Send weather alert notification"""
        if weather_info and 'description' in weather_info:
            if 'rain' in weather_info['description'].lower() or 'storm' in weather_info['description'].lower():
                self.create_notification(
                    user_id,
                    'weather_alert',
                    f'Weather Alert for {destination}',
                    f"Weather warning: {weather_info['description']}. Consider checking your travel plans.",
                    weather_info
                )

notification_service = NotificationService()