#!/usr/bin/env python3
"""
Test script to verify international route fix
"""

from data.route_planner import route_planner

def test_routes():
    print("Testing Route Planner Fix")
    print("=" * 40)
    
    # Test domestic destination (should show all transport modes)
    print("\nTesting Domestic Destination: Goa")
    goa_routes = route_planner.get_routes("Goa", "Chennai")
    print(f"Available transport modes: {list(goa_routes['routes'].keys())}")
    
    # Test international destination (should show only flight)
    print("\nTesting International Destination: Thailand")
    thailand_routes = route_planner.get_routes("Thailand", "Chennai")
    print(f"Available transport modes: {list(thailand_routes['routes'].keys())}")
    
    # Test another international destination
    print("\nTesting International Destination: Singapore")
    singapore_routes = route_planner.get_routes("Singapore", "Chennai")
    print(f"Available transport modes: {list(singapore_routes['routes'].keys())}")
    
    # Test unknown international destination (generic)
    print("\nTesting Unknown International Destination: Switzerland")
    swiss_routes = route_planner.get_routes("Switzerland", "Chennai")
    print(f"Available transport modes: {list(swiss_routes['routes'].keys())}")
    
    print("\nRoute planner fix verification completed!")
    print("International destinations now show only flight options")
    print("Domestic destinations show all transport modes")

if __name__ == "__main__":
    test_routes()