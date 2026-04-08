# 🌍 Travel Recommendation System

A comprehensive travel recommendation system that suggests destinations based on life situations, moods, budget, season, and climate preferences.

## Features

### 🎯 Smart Recommendations Based On:
- **Life Situations**: Heartbreak, Newlywed, College Students, Family, Solo, Friends
- **Moods**: Happy, Peaceful, Adventurous, Romantic, Healing, Party
- **Budget Ranges**: ₹8K to ₹5L+ with detailed breakdowns
- **Seasons**: Best time to visit each destination
- **Climate**: Sunny, Mild, Breezy, Snowy, Tropical
- **Location**: India, International, or Both

### 💰 Budget Breakdown
- Travel costs
- Accommodation
- Food expenses
- Activity costs

### 🏖️ Destinations Included

#### India:
- Goa (Beach paradise)
- Rishikesh (Spiritual healing)
- Kerala Backwaters (Romantic houseboats)
- Manali (Mountain adventure)
- Udaipur (Royal romance)
- Kasol (Budget backpacking)

#### International:
- Thailand (Tropical adventure)
- Switzerland (Alpine romance)
- Bali (Spiritual healing)
- Japan (Cultural peace)

## Installation & Setup

1. **Clone/Download the project**
```bash
cd travel_recommendation_system
```

2. **Install Python dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
python app.py
```

4. **Open your browser**
```
http://localhost:5000
```

## How to Use

1. **Select your life situation** (heartbreak, newlywed, etc.)
2. **Choose your current mood** (happy, peaceful, etc.)
3. **Set your budget range**
4. **Pick preferred season and climate**
5. **Choose location preference** (India/International/Both)
6. **Click "Get Recommendations"**

The system will show you the best matching destinations with:
- Match score
- Budget breakdown
- Best season to visit
- Climate information
- Recommended activities
- Detailed descriptions

## Project Structure
```
travel_recommendation_system/
├── app.py                          # Main Flask application
├── config.py                       # App configuration
├── visualization.py                # Visualization entry module
├── data/
│   ├── analytics.py                # MySQL analytics
│   ├── analytics_fallback.py       # SQLite analytics fallback
│   ├── db_config.py                # MySQL connection config
│   ├── db_fallback.py              # SQLite fallback auth/db
│   ├── destinations.py             # Destination database & logic
│   ├── enhanced_destinations.py    # Enhanced destination dataset
│   ├── itinerary_builder.py        # Itinerary planner logic
│   ├── notifications.py            # Notification handling
│   ├── route_planner.py            # Route planning logic
│   ├── social_features.py          # Social/trip sharing features
│   ├── user_auth.py                # User authentication logic
│   ├── visualizations.py           # Visualization helpers
│   └── weather_service.py          # Weather integrations
├── scripts/
│   ├── create_test_user.py         # Helper to create login test user
│   ├── migrate_analytics.py        # Analytics DB migration helper
│   └── setup_mysql.py              # MySQL setup/bootstrap script
├── tests/
│   ├── test_mysql.py               # MySQL connectivity and auth test
│   ├── test_route_fix.py           # Route planner regression test
│   └── test_user_analytics.py      # User analytics isolation test
├── templates/
│   ├── index.html                   # Base web interface
│   ├── enhanced_index.html          # Enhanced home page
│   ├── recommendations.html         # Recommendation results
│   ├── enhanced_recommendations.html# Enhanced recommendations
│   ├── itinerary.html               # Itinerary page
│   ├── analytics.html               # Analytics dashboard
│   ├── profile.html                 # User profile
│   ├── login.html                   # Login screen
│   ├── register.html                # Registration screen
│   ├── notifications.html           # Notifications view
│   └── shared_trip.html             # Shared trip page
├── static/
│   ├── css/
│   │   ├── style.css               # Base styling
│   │   ├── clean-modern.css        # Modern style variant
│   │   ├── modern-enhancements.css # Enhancement styles
│   │   ├── new-features.css        # Feature-specific styles
│   │   └── premium-style.css       # Premium style variant
│   └── js/
│       ├── script.js               # Base frontend logic
│       └── modern-effects.js       # Modern UI effects
├── requirements.txt                # Python dependencies
└── README.md                       # Project documentation
```

## Helpful Commands

```bash
# Run app
python app.py

# Setup database
python scripts/setup_mysql.py

# Run migration
python scripts/migrate_analytics.py

# Create test user
python scripts/create_test_user.py

# Run test scripts
python tests/test_mysql.py
python tests/test_route_fix.py
python tests/test_user_analytics.py
```

## Customization

### Adding New Destinations
Edit `data/destinations.py` and add new destinations to the `destinations_data` dictionary with:
- Name, life situations, moods
- Budget ranges and breakdowns
- Best seasons and climate
- Activities and description

### Modifying UI
- Edit `templates/index.html` for structure
- Edit `static/css/style.css` for styling
- Edit `static/js/script.js` for functionality

## Example Scenarios

**Heartbreak Recovery**: Recommends Rishikesh, Goa, Bali for healing
**Honeymoon**: Suggests Kerala, Udaipur, Switzerland for romance
**College Trip**: Shows Kasol, Thailand, Goa for budget adventures
**Family Vacation**: Recommends Kerala, Udaipur with family-friendly activities

## Technologies Used
- **Backend**: Python Flask
- **Frontend**: HTML, CSS, JavaScript
- **Data**: Python dictionaries (easily expandable to database)
- **Styling**: CSS Grid, Flexbox, Gradients