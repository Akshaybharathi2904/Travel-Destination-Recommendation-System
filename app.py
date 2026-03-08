from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash
import json
from data.destinations import get_recommendations

# Database selection based on config
try:
    from config import USE_MYSQL
except ImportError:
    USE_MYSQL = True  # Default to trying MySQL

# Try to import modules with fallbacks
try:
    from data.weather_service import weather_service
except ImportError:
    weather_service = None

try:
    from data.social_features import social_features
except ImportError:
    social_features = None

try:
    from data.notifications import notification_service
except ImportError:
    notification_service = None

try:
    from data.itinerary_builder import itinerary_builder
except ImportError:
    itinerary_builder = None

try:
    from data.ml_engine import ml_engine
except ImportError:
    ml_engine = None

try:
    from data.route_planner import route_planner
except ImportError:
    route_planner = None

# Analytics with fallback
if USE_MYSQL:
    try:
        from data.db_config import db_config
        conn = db_config.get_connection()
        if conn:
            conn.close()
            from data.analytics import analytics
            print("Using MySQL for analytics")
        else:
            raise Exception("MySQL connection failed")
    except Exception as e:
        print(f"Analytics MySQL failed, using SQLite fallback: {e}")
        try:
            from data.analytics_fallback import analytics_fallback as analytics
        except ImportError:
            analytics = None
else:
    print("Using SQLite for analytics (MySQL disabled in config)")
    try:
        from data.analytics_fallback import analytics_fallback as analytics
    except ImportError:
        analytics = None

# Visualizations with fallback
try:
    from data.db_config import db_config
    conn = db_config.get_connection()
    if conn:
        conn.close()
        from data.visualizations import visualizations
        print("Using MySQL for visualizations")
    else:
        raise Exception("MySQL connection failed")
except Exception as e:
    print(f"Visualizations MySQL failed, using SQLite fallback: {e}")
    try:
        from data.visualizations_fallback import visualizations_fallback as visualizations
    except ImportError:
        visualizations = None

# User auth with fallback
try:
    from data.db_config import db_config
    conn = db_config.get_connection()
    if conn:
        conn.close()
        from data.user_auth import user_auth
        print("Using MySQL for user authentication")
    else:
        raise Exception("MySQL connection failed")
except Exception as e:
    print(f"MySQL failed, using SQLite fallback: {e}")
    try:
        from data.db_fallback import user_auth_fallback as user_auth
    except ImportError:
        user_auth = None

app = Flask(__name__)
app.secret_key = 'travel_rec_secret_key'

@app.route('/')
def index():
    if user_auth and 'user' not in session:
        return redirect(url_for('login'))
    return render_template('index.html', user=session.get('user'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if not user_auth:
        flash('Authentication system not available')
        return render_template('login.html')
        
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        try:
            user = user_auth.login_user(email, password)
            if user:
                session['user'] = user
                return redirect(url_for('index'))
            else:
                flash('Invalid email or password')
        except Exception as e:
            print(f"Login error: {e}")
            flash('Database connection error. Please try again.')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if not user_auth:
        flash('Authentication system not available')
        return render_template('register.html', cities=[])
        
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        location = request.form.get('location')
        
        user_id = user_auth.register_user(email, password, name, location)
        if user_id:
            user = {'id': user_id, 'name': name, 'location': location, 'email': email}
            session['user'] = user
            return redirect(url_for('index'))
        else:
            flash('Email already exists')
    
    cities = route_planner.get_all_major_cities() if route_planner else []
    return render_template('register.html', cities=cities)

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

@app.route('/recommend', methods=['POST'])
def recommend():
    # Get form data
    life_situation = request.form.get('life_situation')
    mood = request.form.get('mood')
    budget_range = request.form.get('budget_range')
    season = request.form.get('season')
    climate = request.form.get('climate')
    location_type = request.form.get('location_type')
    
    # Get recommendations
    recommendations = get_recommendations(
        life_situation, mood, budget_range, season, climate, location_type
    )
    
    # Log search for analytics
    search_data = {
        'life_situation': life_situation,
        'mood': mood,
        'budget_range': budget_range,
        'season': season,
        'climate': climate,
        'location_type': location_type
    }
    user_id = session.get('user', {}).get('id')
    search_id = None
    
    if analytics:
        search_id = analytics.log_search(search_data, len(recommendations), user_id)
    
    # Save to user history if logged in
    if user_auth and 'user' in session:
        user_auth.save_search_history(session['user']['id'], search_data)
    
    # Log interactions for each recommendation
    if analytics:
        for rec in recommendations:
            analytics.log_interaction(search_id, rec['destination']['name'], rec['match_score'])
    
    # Add enhanced features if available
    enhanced_recommendations = []
    user_location = session.get('user', {}).get('location', 'Chennai')
    
    for rec in recommendations:
        enhanced_rec = rec.copy()
        
        # Add ML-based similar destinations
        if ml_engine:
            similar_destinations = ml_engine.get_similar_destinations(
                rec['destination']['name'], 3, location_type, budget_range
            )
            enhanced_rec['similar_destinations'] = similar_destinations
        
        # Add route information
        if route_planner:
            dest_name = rec['destination']['name']
            route_info = route_planner.get_routes(dest_name, user_location)
            enhanced_rec['route_info'] = route_info
        
        # Add weather information
        if weather_service:
            weather_info = weather_service.get_current_weather(rec['destination']['name'])
            enhanced_rec['weather'] = weather_info
            
            # Send weather alerts if needed
            if weather_info and user_id and notification_service:
                notification_service.send_weather_alert(user_id, rec['destination']['name'], weather_info)
        
        # Add user reviews
        if social_features:
            reviews = social_features.get_reviews(rec['destination']['name'], 3)
            enhanced_rec['reviews'] = reviews
        
        enhanced_recommendations.append(enhanced_rec)
    
    # Store in session and redirect
    session['recommendations'] = enhanced_recommendations
    session['form_data'] = search_data
    session['search_id'] = search_id
    
    return redirect(url_for('recommendations'))

@app.route('/recommendations')
def recommendations():
    if user_auth and 'user' not in session:
        return redirect(url_for('login'))
    
    recommendations = session.get('recommendations', [])
    form_data = session.get('form_data', {})
    return render_template('recommendations.html', 
                         recommendations=recommendations, 
                         form_data=form_data, 
                         user=session.get('user'))

@app.route('/profile')
def profile():
    if user_auth and 'user' not in session:
        return redirect(url_for('login'))
    
    user_id = session.get('user', {}).get('id')
    favorites = []
    search_history = []
    
    if user_auth and user_id:
        try:
            favorites = user_auth.get_favorites(user_id)
            search_history = user_auth.get_search_history(user_id, 10)
        except:
            pass
    
    return render_template('profile.html', 
                         user=session.get('user'), 
                         favorites=favorites, 
                         search_history=search_history)

@app.route('/add_favorite', methods=['POST'])
def add_favorite():
    if not user_auth or 'user' not in session:
        return jsonify({'status': 'error', 'message': 'Not logged in'})
    
    data = request.get_json()
    user_id = session['user']['id']
    destination = data.get('destination')
    
    try:
        user_auth.add_favorite(user_id, destination)
        return jsonify({'status': 'success'})
    except:
        return jsonify({'status': 'error', 'message': 'Failed to add favorite'})

@app.route('/itinerary')  
def itinerary():
    if user_auth and 'user' not in session:
        return redirect(url_for('login'))
    
    itineraries = []
    if itinerary_builder and 'user' in session:
        try:
            user_id = session['user']['id']
            itineraries = itinerary_builder.get_user_itineraries(user_id)
        except:
            pass
    
     
    return render_template('itinerary.html', 
                         itineraries=itineraries, 
                         user=session.get('user'))  

@app.route('/notifications')
def notifications():
    if user_auth and 'user' not in session:
        return redirect(url_for('login'))
    
    notifications_list = []
    if notification_service and 'user' in session:
        try:
            user_id = session['user']['id']
            notifications_list = notification_service.get_user_notifications(user_id)
        except:
            pass
    
    return render_template('notifications.html', 
                         notifications=notifications_list, 
                         user=session.get('user'))

@app.route('/analytics')
def analytics_dashboard():
    if user_auth and 'user' not in session:
        return redirect(url_for('login'))
    
    # Return basic analytics page with empty data if modules not available
    return render_template('analytics.html', 
                         mood_chart='',
                         budget_chart='',
                         seasonal_chart='',
                         popular_chart='',
                         heatmap_chart='',
                         popular_destinations=[],
                         mood_trends=[],
                         user=session.get('user'))

@app.route('/add_review', methods=['POST'])
def add_review():
    if not social_features or not user_auth or 'user' not in session:
        return jsonify({'status': 'error', 'message': 'Not logged in'})
    
    data = request.get_json()
    user_id = session['user']['id']
    destination = data.get('destination')
    rating = data.get('rating')
    review = data.get('review')
    
    try:
        social_features.add_review(user_id, destination, rating, review)
        return jsonify({'status': 'success'})
    except Exception as e:
        print(f"Review error: {e}")
        return jsonify({'status': 'error', 'message': 'Failed to add review'})

@app.route('/share_trip', methods=['POST'])
def share_trip():
    if not social_features or not user_auth or 'user' not in session:
        return jsonify({'status': 'error', 'message': 'Not logged in'})
    
    data = request.get_json()
    user_id = session['user']['id']
    trip_name = data.get('trip_name')
    destinations = data.get('destinations', [])
    
    try:
        share_code = social_features.share_trip(user_id, trip_name, destinations)
        return jsonify({'status': 'success', 'share_code': share_code})
    except Exception as e:
        print(f"Share error: {e}")
        return jsonify({'status': 'error', 'message': 'Failed to share trip'})

@app.route('/api/rate_destination', methods=['POST'])
def rate_destination():
    if not social_features or not user_auth or 'user' not in session:
        return jsonify({'status': 'error', 'message': 'Not logged in'})
    
    data = request.get_json()
    user_id = session['user']['id']
    destination = data.get('destination')
    rating = data.get('rating')
    
    try:
        social_features.add_review(user_id, destination, rating, '')
        return jsonify({'status': 'success'})
    except:
        return jsonify({'status': 'error'})

@app.route('/api/click_destination', methods=['POST'])
def click_destination():
    data = request.get_json()
    destination = data.get('destination')
    search_id = session.get('search_id')
    
    if analytics and search_id:
        try:
            analytics.log_interaction(search_id, destination, 0, 'click')
        except:
            pass
    
    return jsonify({'status': 'success'})

if __name__ == '__main__':
    app.run(debug=True)