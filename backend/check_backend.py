#!/usr/bin/env python3
"""
Script to check if the backend is running and healthy
"""

import requests
import sys
import time

def check_backend_health():
    """Check if the backend API is healthy and responding"""
    try:
        # Try to connect to the health endpoint
        response = requests.get('http://localhost:5000/api/health', timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ Backend is running and healthy")
            print(f"   Status: {data.get('status', 'Unknown')}")
            print(f"   Timestamp: {data.get('timestamp', 'Unknown')}")
            return True
        else:
            print(f"❌ Backend returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Backend is not running or not accessible")
        print("   Please make sure the backend server is running on port 5000")
        return False
    except requests.exceptions.Timeout:
        print("❌ Backend request timed out")
        return False
    except Exception as e:
        print(f"❌ Error checking backend health: {e}")
        return False

def check_endpoints():
    """Check if key endpoints are accessible"""
    endpoints = [
        ('/api/resources', 'GET'),
        ('/api/resources/types', 'GET'),
        ('/api/bookings', 'GET'),
        ('/api/timeslots/1', 'GET', {'date': '2025-11-20'})  # Assuming resource ID 1 exists
    ]
    
    print("\nChecking API endpoints:")
    all_good = True
    
    for endpoint, method, *params in endpoints:
        try:
            url = f"http://localhost:5000{endpoint}"
            kwargs = params[0] if params else {}
            
            if method == 'GET':
                response = requests.get(url, params=kwargs, timeout=5)
            else:
                response = requests.post(url, json=kwargs, timeout=5)
                
            if response.status_code == 200:
                print(f"  ✅ {method} {endpoint} - OK")
            else:
                print(f"  ⚠️  {method} {endpoint} - Status {response.status_code}")
                all_good = False
        except Exception as e:
            print(f"  ❌ {method} {endpoint} - Error: {e}")
            all_good = False
    
    return all_good

def main():
    """Main function to run all checks"""
    print("Backend Health Check")
    print("=" * 20)
    
    # Check if backend is running
    if not check_backend_health():
        return 1
    
    # Check endpoints
    if not check_endpoints():
        return 1
    
    print("\n🎉 All checks passed! Backend is working correctly.")
    return 0

if __name__ == '__main__':
    sys.exit(main())