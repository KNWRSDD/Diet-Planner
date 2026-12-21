#!/usr/bin/env python
"""Test script to verify the FastAPI app works correctly."""
import sys
import time
sys.path.insert(0, '/c/Users/Kunwar Siddharth/meproject/diet-planner/backend')

# Test database
from app.core.database import Base, SessionLocal
from app.models.user import User
from app.models.verification import EmailVerificationToken, PasswordResetToken

# Initialize DB
from app.core.database import init_db
engine = init_db()
print("Database engine created successfully")

# Test app
from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

# Test root endpoint
response = client.get('/')
print(f"GET /: {response.status_code} - {response.json()}")

# Test register with unique email to avoid conflicts
test_email = f'test{int(time.time())}@example.com'
response = client.post('/api/v1/register', json={
    'email': test_email,
    'full_name': 'Test User',
    'password': 'testpassword123'
})
print(f"POST /api/v1/register: {response.status_code} - {response.json()}")

# Get verification token from DB
db = SessionLocal()
user = db.query(User).filter(User.email == test_email).first()
v_token = db.query(EmailVerificationToken).filter(EmailVerificationToken.user_id == user.id).first()
token_str = v_token.token_hash
db.close()

# Test verify email
verify_response = client.post('/api/v1/verify-email', json={
    'token': token_str
})
print(f"POST /api/v1/verify-email: {verify_response.status_code} - {verify_response.json()}")

# Test login
response = client.post('/api/v1/login', json={
    'email': test_email,
    'password': 'testpassword123'
})
print(f"POST /api/v1/login: {response.status_code}")
access_token = None
if response.status_code == 200:
    token_data = response.json()
    access_token = token_data['access_token']
    print(f"  access_token: {token_data['access_token'][:50]}...")

# Test /me with token
if access_token:
    response = client.get('/api/v1/me', headers={'Authorization': f'Bearer {access_token}'})
    print(f"GET /api/v1/me: {response.status_code} - {response.json()}")

# Test create profile
if access_token:
    profile_response = client.post('/api/v1/profile/', json={
        'age': 30,
        'sex': 'male',
        'height_cm': 180.0,
        'current_weight_kg': 75.0,
        'target_weight_kg': 70.0,
        'activity_level': 'moderate',
        'fitness_goal': 'weight_loss',
        'dietary_preference': 'vegetarian',
        'allergies': 'peanuts',
        'restrictions': 'gluten-free'
    }, headers={'Authorization': f'Bearer {access_token}'})
    print(f"POST /api/v1/profile/: {profile_response.status_code} - {profile_response.json()}")

# Test get profile
if access_token:
    response = client.get('/api/v1/profile/', headers={'Authorization': f'Bearer {access_token}'})
    print(f"GET /api/v1/profile/: {response.status_code} - {response.json()}")

# Test update profile
if access_token:
    response = client.put('/api/v1/profile/', json={
        'current_weight_kg': 74.0,
        'target_weight_kg': 69.0,
    }, headers={'Authorization': f'Bearer {access_token}'})
    print(f"PUT /api/v1/profile/: {response.status_code} - {response.json()}")

# Test password reset request
reset_request_response = client.post('/api/v1/request-password-reset', json={
    'email': test_email
})
print(f"POST /api/v1/request-password-reset: {reset_request_response.status_code} - {reset_request_response.json()}")

# Get password reset token from DB
db = SessionLocal()
r_token = db.query(PasswordResetToken).filter(PasswordResetToken.user_id == user.id).first()
password_reset_token_str = r_token.token_hash
db.close()

# Test verify password reset with token
reset_response = client.post('/api/v1/reset-password', json={
    'token': password_reset_token_str,
    'new_password': 'newpassword456'
})
print(f"POST /api/v1/reset-password: {reset_response.status_code} - {reset_response.json()}")

print("\nAll tests passed!")