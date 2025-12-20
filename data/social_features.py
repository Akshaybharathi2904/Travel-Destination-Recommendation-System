import sqlite3
from datetime import datetime
import json

class SocialFeatures:
    def __init__(self):
        self.init_db()
    
    def init_db(self):
        """Initialize social features database"""
        conn = sqlite3.connect('travel_social.db')
        cursor = conn.cursor()
        
        # User reviews table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_reviews (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                destination TEXT,
                rating INTEGER,
                review TEXT,
                photos TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Trip sharing table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS shared_trips (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                trip_name TEXT,
                destinations TEXT,
                share_code TEXT UNIQUE,
                is_public BOOLEAN DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Group trips table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS group_trips (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                creator_id INTEGER,
                trip_name TEXT,
                destinations TEXT,
                members TEXT,
                status TEXT DEFAULT 'planning',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_review(self, user_id, destination, rating, review, photos=None):
        """Add user review for destination"""
        conn = sqlite3.connect('travel_social.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO user_reviews (user_id, destination, rating, review, photos)
            VALUES (?, ?, ?, ?, ?)
        ''', (user_id, destination, rating, review, json.dumps(photos) if photos else None))
        conn.commit()
        conn.close()
    
    def get_reviews(self, destination, limit=10):
        """Get reviews for a destination"""
        conn = sqlite3.connect('travel_social.db')
        cursor = conn.cursor()
        cursor.execute('''
            SELECT rating, review, photos, created_at
            FROM user_reviews
            WHERE destination = ?
            ORDER BY created_at DESC
            LIMIT ?
        ''', (destination, limit))
        reviews = cursor.fetchall()
        conn.close()
        return reviews
    
    def share_trip(self, user_id, trip_name, destinations):
        """Share a trip and return share code"""
        return self.create_shared_trip(user_id, trip_name, destinations)
    
    def create_shared_trip(self, user_id, trip_name, destinations):
        """Create shareable trip"""
        import uuid
        share_code = str(uuid.uuid4())[:8]
        
        conn = sqlite3.connect('travel_social.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO shared_trips (user_id, trip_name, destinations, share_code)
            VALUES (?, ?, ?, ?)
        ''', (user_id, trip_name, json.dumps(destinations), share_code))
        conn.commit()
        conn.close()
        return share_code
    
    def get_shared_trip(self, share_code):
        """Get shared trip by code"""
        conn = sqlite3.connect('travel_social.db')
        cursor = conn.cursor()
        cursor.execute('''
            SELECT trip_name, destinations, created_at
            FROM shared_trips
            WHERE share_code = ?
        ''', (share_code,))
        trip = cursor.fetchone()
        conn.close()
        return trip

social_features = SocialFeatures()