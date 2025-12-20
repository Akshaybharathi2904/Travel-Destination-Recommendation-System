# Configuration file for Travel Recommendation System

# Database Configuration
USE_MYSQL = True  # Set to False to use SQLite fallback

# API Keys (Replace with your actual keys)
OPENWEATHER_API_KEY = "your_openweather_api_key_here"  # Get from https://openweathermap.org/api

# Security
SECRET_KEY = "travel_rec_secret_key_change_in_production"

# Feature Flags
ENABLE_WEATHER = True
ENABLE_SOCIAL_FEATURES = True
ENABLE_NOTIFICATIONS = True
ENABLE_ITINERARY_BUILDER = True

# Rate Limiting
API_RATE_LIMIT = 100  # requests per hour per user

# File Upload Settings
MAX_PHOTO_SIZE = 5 * 1024 * 1024  # 5MB
ALLOWED_PHOTO_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

# Email Settings (for notifications)
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_USERNAME = "your_email@gmail.com"
EMAIL_PASSWORD = "your_app_password"

# Cache Settings
CACHE_TIMEOUT = 3600  # 1 hour in seconds