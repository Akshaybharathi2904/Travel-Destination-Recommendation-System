# Project Structure

## Root
- app.py: Main Flask entry point
- config.py: Application configuration
- visualization.py: Visualization entry module
- requirements.txt: Python dependencies
- README.md: Project usage and setup guide

## data/
- Core business logic, database access, recommendation logic, and utilities
- Includes authentication, analytics, route planning, itinerary, notifications, weather, and visualization modules

## scripts/
- create_test_user.py: Creates and validates a test user
- migrate_analytics.py: Migrates analytics schema
- setup_mysql.py: Initializes MySQL schema and tables

## tests/
- test_mysql.py: Tests MySQL connectivity and login flow
- test_route_fix.py: Verifies international route behavior
- test_user_analytics.py: Verifies user-specific analytics isolation

## templates/
- All HTML templates for pages like index, recommendations, login/register, profile, itinerary, analytics, notifications, and shared trips

## static/
- css/: All styling variants and enhancement styles
- js/: Frontend behavior scripts and effects
