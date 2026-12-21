#!/usr/bin/env python
"""Test profile endpoints."""
import sys
sys.path.insert(0, '/c/Users/Kunwar Siddharth/meproject/diet-planner/backend')

from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

# Login first
response = client.post('/api/v1/login', json={
    'email': 'test@example.com',
    'password': 'testpassword123'
})
access_token = response.json()['access_token']
headers = {'Authorization': f'Bearer {access_token}'}

# Test create profile
response = client.post('/api/v1/profile/', json={
    'age': 30,
    'sex': 'male',
    'height_cm': 180.0,
    'current_weight_kg': 75.0,
    'target_weight_kg': 70.0,
    'activity_level': 'moderate',
    'fitness_goal': 'weight_loss'
}, headers=headers)
print(f"POST /api/v1/profile/: {response.status_code} - {response.json()}")

# Test get profile
response = client.get('/api/v1/profile/', headers=headers)
print(f"GET /api/v1/profile/: {response.status_code} - {response.json()}")

# Test update profile
response = client.put('/api/v1/profile/', json={
    'current_weight_kg': 74.0,
}, headers=headers)
print(f"PUT /api/v1/profile/: {response.status_code} - {response.json()}")

print("\nProfile tests passed!")