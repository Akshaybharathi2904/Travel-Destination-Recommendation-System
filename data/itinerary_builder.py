import sqlite3
import json
from datetime import datetime, timedelta

class ItineraryBuilder:
    def __init__(self):
        self.init_db()
    
    def init_db(self):
        """Initialize itinerary database"""
        conn = sqlite3.connect('travel_itineraries.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS itineraries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                name TEXT,
                destinations TEXT,
                start_date DATE,
                end_date DATE,
                budget REAL,
                activities TEXT,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS packing_lists (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                itinerary_id INTEGER,
                items TEXT,
                climate TEXT,
                duration INTEGER,
                FOREIGN KEY (itinerary_id) REFERENCES itineraries (id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def create_itinerary(self, user_id, name, destinations, start_date, end_date, budget=None):
        """Create new itinerary"""
        conn = sqlite3.connect('travel_itineraries.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO itineraries (user_id, name, destinations, start_date, end_date, budget)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (user_id, name, json.dumps(destinations), start_date, end_date, budget))
        itinerary_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return itinerary_id
    
    def get_user_itineraries(self, user_id):
        """Get all itineraries for a user"""
        conn = sqlite3.connect('travel_itineraries.db')
        cursor = conn.cursor()
        cursor.execute('''
            SELECT id, name, destinations, start_date, end_date, budget, created_at
            FROM itineraries
            WHERE user_id = ?
            ORDER BY created_at DESC
        ''', (user_id,))
        itineraries = cursor.fetchall()
        conn.close()
        return itineraries
    
    def generate_packing_list(self, climate, duration, activities=None):
        """Generate packing list based on climate and duration"""
        base_items = ['Passport', 'Phone charger', 'Medications', 'Underwear', 'Socks']
        
        climate_items = {
            'tropical': ['Sunscreen', 'Light clothes', 'Swimwear', 'Hat', 'Sandals'],
            'cold': ['Warm jacket', 'Thermal wear', 'Gloves', 'Warm socks', 'Boots'],
            'mild': ['Light jacket', 'Comfortable shoes', 'Casual clothes'],
            'rainy': ['Umbrella', 'Rain jacket', 'Waterproof shoes']
        }
        
        duration_items = {
            'short': [],  # 1-3 days
            'medium': ['Extra clothes', 'Toiletries'],  # 4-7 days
            'long': ['Laundry bag', 'Extra toiletries', 'First aid kit']  # 8+ days
        }
        
        duration_category = 'short' if duration <= 3 else 'medium' if duration <= 7 else 'long'
        
        packing_list = base_items + climate_items.get(climate.lower(), []) + duration_items[duration_category]
        
        if activities:
            activity_items = {
                'adventure': ['Hiking boots', 'Backpack', 'Water bottle'],
                'beach': ['Swimwear', 'Beach towel', 'Flip flops'],
                'cultural': ['Comfortable walking shoes', 'Camera'],
                'business': ['Formal clothes', 'Laptop', 'Business cards']
            }
            for activity in activities:
                packing_list.extend(activity_items.get(activity.lower(), []))
        
        return list(set(packing_list))  # Remove duplicates
    
    def save_packing_list(self, itinerary_id, items, climate, duration):
        """Save packing list for itinerary"""
        conn = sqlite3.connect('travel_itineraries.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT OR REPLACE INTO packing_lists (itinerary_id, items, climate, duration)
            VALUES (?, ?, ?, ?)
        ''', (itinerary_id, json.dumps(items), climate, duration))
        conn.commit()
        conn.close()

itinerary_builder = ItineraryBuilder()