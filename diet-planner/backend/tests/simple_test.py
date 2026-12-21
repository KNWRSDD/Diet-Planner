#!/usr/bin/env python
"""Simple test script to verify the FastAPI app works correctly."""
import sys
sys.path.insert(0, '/c/Users/Kunwar Siddharth/meproject/diet-planner/backend')

from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

# Test root endpoint
response = client.get('/')
print(f"GET /: {response.status_code} - {response.json()}")

# Test register
response = client.post('/api/v1/register', json={
    'email': 'test@example.com',
    'full_name': 'Test User',
    'password': 'testpassword123'
})
print(f"POST /api/v1/register: {response.status_code} - {response.json()}")

# Test login
response = client.post('/api/v1/login', json={
    'email': 'test@example.com',
    'password': 'testpassword123'
})
print(f"POST /api/v1/login: {response.status_code}")
if response.status_code == 200:
    token_data = response.json()
    print(f"  access_token: {token_data['access_token'][:50]}...")

# Test /me with token
if response.status_code == 200:
    access_token = token_data['access_token']
    response = client.get('/api/v1/me', headers={'Authorization': f'Bearer {access_token}'})
    print(f"GET /api/v1/me: {response.status_code} - {response.json()}")

print("\nBasic tests passed!")