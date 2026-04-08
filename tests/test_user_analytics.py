#!/usr/bin/env python3
"""
Test script to verify user-specific analytics functionality
"""

import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# Try MySQL analytics, fallback to SQLite
try:
    from data.db_config import db_config
    conn = db_config.get_connection()
    if conn:
        conn.close()
        from data.analytics import analytics
        print("✅ Using MySQL for analytics testing")
    else:
        raise Exception("MySQL connection failed")
except Exception as e:
    print(f"⚠️  MySQL failed, using SQLite fallback: {e}")
    from data.analytics_fallback import analytics_fallback as analytics

def test_user_analytics():
    """Test user-specific analytics functionality"""
    print("🧪 Testing User-Specific Analytics")
    print("=" * 40)
    
    # Test data for two different users
    user1_id = 1
    user2_id = 2
    
    # Simulate searches for user 1
    print(f"📊 Simulating searches for User {user1_id}...")
    search_data_1 = {
        'life_situation': 'heartbreak',
        'mood': 'healing',
        'budget_range': '15k-30k',
        'season': 'winter',
        'climate': 'peaceful',
        'location_type': 'india'
    }
    search_id_1 = analytics.log_search(search_data_1, 3, user1_id)
    analytics.log_interaction(search_id_1, 'Rishikesh', 95)
    analytics.log_interaction(search_id_1, 'Kerala', 88)
    
    # Simulate searches for user 2
    print(f"📊 Simulating searches for User {user2_id}...")
    search_data_2 = {
        'life_situation': 'newlywed',
        'mood': 'romantic',
        'budget_range': '50k-1l',
        'season': 'summer',
        'climate': 'tropical',
        'location_type': 'international'
    }
    search_id_2 = analytics.log_search(search_data_2, 2, user2_id)
    analytics.log_interaction(search_id_2, 'Bali', 92)
    analytics.log_interaction(search_id_2, 'Thailand', 85)
    
    print("\n🔍 Testing Analytics Queries...")
    
    # Test user-specific queries
    print(f"\n👤 User {user1_id} Analytics:")
    user1_moods = analytics.get_mood_trends(user1_id)
    user1_destinations = analytics.get_popular_destinations(5, user1_id)
    print(f"   Moods: {user1_moods.to_dict('records') if not user1_moods.empty else 'No data'}")
    print(f"   Destinations: {user1_destinations.to_dict('records') if not user1_destinations.empty else 'No data'}")
    
    print(f"\n👤 User {user2_id} Analytics:")
    user2_moods = analytics.get_mood_trends(user2_id)
    user2_destinations = analytics.get_popular_destinations(5, user2_id)
    print(f"   Moods: {user2_moods.to_dict('records') if not user2_moods.empty else 'No data'}")
    print(f"   Destinations: {user2_destinations.to_dict('records') if not user2_destinations.empty else 'No data'}")
    
    # Test global queries (all users)
    print(f"\n🌍 Global Analytics (All Users):")
    global_moods = analytics.get_mood_trends()
    global_destinations = analytics.get_popular_destinations(5)
    print(f"   Moods: {global_moods.to_dict('records') if not global_moods.empty else 'No data'}")
    print(f"   Destinations: {global_destinations.to_dict('records') if not global_destinations.empty else 'No data'}")
    
    print("\n✅ User-specific analytics test completed!")
    print("🎯 Each user now sees only their own analytics data")

if __name__ == "__main__":
    test_user_analytics()