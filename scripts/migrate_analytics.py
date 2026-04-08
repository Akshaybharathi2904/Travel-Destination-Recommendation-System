#!/usr/bin/env python3
"""
Database migration script to add user_id column to existing analytics tables
"""

import os
import sqlite3
import sys
import mysql.connector

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from data.db_config import db_config

def migrate_mysql():
    """Migrate MySQL analytics tables"""
    try:
        conn = db_config.get_connection()
        if not conn:
            print("MySQL connection failed, skipping MySQL migration")
            return
        
        cursor = conn.cursor()
        
        # Check if user_id column exists in user_searches
        cursor.execute("""
            SELECT COUNT(*) 
            FROM INFORMATION_SCHEMA.COLUMNS 
            WHERE TABLE_SCHEMA = %s 
            AND TABLE_NAME = 'user_searches' 
            AND COLUMN_NAME = 'user_id'
        """, (db_config.config['database'],))
        
        if cursor.fetchone()[0] == 0:
            print("Adding user_id column to MySQL user_searches table...")
            cursor.execute("ALTER TABLE user_searches ADD COLUMN user_id INT")
            cursor.execute("ALTER TABLE user_searches ADD FOREIGN KEY (user_id) REFERENCES users (id)")
            print("✅ MySQL migration completed")
        else:
            print("✅ MySQL user_searches table already has user_id column")
        
        conn.commit()
        cursor.close()
        conn.close()
        
    except Exception as e:
        print(f"❌ MySQL migration failed: {e}")

def migrate_sqlite():
    """Migrate SQLite analytics tables"""
    try:
        db_path = os.path.join(PROJECT_ROOT, 'data', 'analytics_fallback.db')
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Check if user_id column exists
        cursor.execute("PRAGMA table_info(user_searches)")
        columns = [column[1] for column in cursor.fetchall()]
        
        if 'user_id' not in columns:
            print("Adding user_id column to SQLite user_searches table...")
            cursor.execute("ALTER TABLE user_searches ADD COLUMN user_id INTEGER")
            print("✅ SQLite migration completed")
        else:
            print("✅ SQLite user_searches table already has user_id column")
        
        conn.commit()
        conn.close()
        
    except Exception as e:
        print(f"❌ SQLite migration failed: {e}")

if __name__ == "__main__":
    print("🔄 Starting analytics database migration...")
    print("=" * 50)
    
    # Migrate MySQL
    migrate_mysql()
    
    # Migrate SQLite
    migrate_sqlite()
    
    print("=" * 50)
    print("🎉 Migration completed!")
    print("\nNow when new users register, their analytics will be isolated from other users.")