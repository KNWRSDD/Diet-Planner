# API Contract Specifications

## Overview
Both Web and Mobile backends must implement identical API endpoints following these contracts.

## Base URL
- Web Backend: `http://localhost:8000/api/v1`
- Mobile Backend: `http://localhost:8001/api/v1`

## Authentication Endpoints

### POST /api/v1/auth/register
Register a new user.

**Request Body:**
```json
{
  "email": "string (required, email format)",
  "username": "string (required, 3-50 chars)",
  "password": "string (required, min 8 chars)",
  "first_name": "string (optional)",
  "last_name": "string (optional)",
  "gender": "male|female|other|not_specified (optional)"
}
```

**Response:**
```json
{
  "success": true,
  "message": "User registered successfully",
  "data": {
    "id": "uuid",
    "email": "string",
    "username": "string",
    "role": "user",
    "is_active": true
  }
}
```

### POST /api/v1/auth/login
Authenticate user and return tokens.

**Request Body:**
```json
{
  "email": "string (required)",
  "password": "string (required)"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Login successful",
  "data": {
    "access_token": "jwt_string",
    "refresh_token": "jwt_string",
    "token_type": "bearer",
    "expires_in": 3600,
    "user": {
      "id": "uuid",
      "email": "string",
      "username": "string",
      "role": "user|trainer|admin"
    }
  }
}
```

### POST /api/v1/auth/refresh
Refresh access token.

**Request Body:**
```json
{
  "refresh_token": "jwt_string (required)"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "access_token": "new_jwt_string",
    "refresh_token": "new_jwt_string",
    "token_type": "bearer",
    "expires_in": 3600
  }
}
```

### POST /api/v1/auth/logout
Logout and revoke refresh token.

**Headers:**
- Authorization: Bearer <access_token>

**Response:**
```json
{
  "success": true,
  "message": "Logged out successfully"
}
```

## User Profile Endpoints

### GET /api/v1/users/me
Get current user profile.

**Headers:**
- Authorization: Bearer <access_token>

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "email": "string",
    "username": "string",
    "first_name": "string",
    "last_name": "string",
    "gender": "male|female|other|not_specified",
    "role": "user|trainer|admin",
    "height": "number (cm)",
    "weight": "number (kg)",
    "age": "number",
    "activity_level": "sedentary|light|moderate|active|very_active",
    "goal_type": "weight_loss|muscle_gain|maintenance|health_focus",
    "is_active": true,
    "created_at": "datetime",
    "updated_at": "datetime"
  }
}
```

### PUT /api/v1/users/me
Update current user profile.

**Headers:**
- Authorization: Bearer <access_token>

**Request Body:**
```json
{
  "first_name": "string (optional)",
  "last_name": "string (optional)",
  "height": "number (optional, cm)",
  "weight": "number (optional, kg)",
  "age": "integer (optional)",
  "activity_level": "sedentary|light|moderate|active|very_active (optional)",
  "goal_type": "weight_loss|muscle_gain|maintenance|health_focus (optional)"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Profile updated successfully",
  "data": { ...updated_user... }
}
```

## Nutrition Calculator Endpoints

### POST /api/v1/nutrition/calculate
Calculate daily nutrition requirements.

**Headers:**
- Authorization: Bearer <access_token>

**Request Body:**
```json
{
  "weight": "number (kg, required)",
  "height": "number (cm, required)",
  "age": "integer (required)",
  "gender": "male|female|other (required)",
  "activity_level": "sedentary|light|moderate|active|very_active (required)",
  "goal_type": "weight_loss|muscle_gain|maintenance|health_focus (required)",
  "desired_weight": "number (optional, kg)",
  "duration_weeks": "integer (optional)"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "calories": "number",
    "protein": "number (grams)",
    "carbs": "number (grams)",
    "fat": "number (grams)",
    "fiber": "number (grams)"
  }
}
```

## Indian Food Database Endpoints

### GET /api/v1/foods
Search for foods with filtering.

**Headers:**
- Authorization: Bearer <access_token>

**Query Parameters:**
- search: "string (optional)"
- cuisine: "north_indian|south_indian|... (optional)"
- category: "string (optional)"
- page: "integer (default: 1)"
- per_page: "integer (default: 20, max: 100)"

**Response:**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": "uuid",
        "name": "string",
        "serving_size": "number (grams)",
        "calories": "number",
        "protein": "number (grams)",
        "carbs": "number (grams)",
        "fat": "number (grams)",
        "fiber": "number (grams)",
        "sugar": "number (grams)",
        "sodium": "number (mg)",
        "calcium": "number (mg)",
        "iron": "number (mg)",
        "vitamin_c": "number (mg)",
        "cuisine_type": "north_indian|south_indian|...",
        "is_indian_food": true,
        "category": "string"
      }
    ],
    "total": "integer",
    "page": "integer",
    "per_page": "integer",
    "has_next": "boolean",
    "has_prev": "boolean"
  }
}
```

### GET /api/v1/foods/{food_id}
Get specific food item.

**Response:**
```json
{
  "success": true,
  "data": { ...food_item... }
}
```

## Diet Planning Endpoints

### POST /api/v1/diet-plans
Generate automatic diet plan.

**Headers:**
- Authorization: Bearer <access_token>

**Request Body:**
```json
{
  "goal_type": "weight_loss|muscle_gain|maintenance|health_focus (required)",
  "preferred_cuisines": ["north_indian", ...] (optional)",
  "meal_frequency": "twice_daily|three_times_daily|four_times_daily|five_times_daily (optional)",
  "allergies": ["string"] (optional),
  "dietary_restrictions": ["string"] (optional)"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "plan_id": "uuid",
    "user_id": "uuid",
    "generated_date": "datetime",
    "calories": "number",
    "meals": [
      {
        "meal_type": "breakfast|lunch|dinner|snack",
        "foods": [...],
        "total_calories": "number"
      }
    ],
    "nutrition_summary": {
      "calories": "number",
      "protein": "number",
      "carbs": "number",
      "fat": "number",
      "fiber": "number"
    },
    "shopping_list": [
      {
        "name": "string",
        "quantity": "number",
        "unit": "string",
        "estimated_price": "number"
      }
    ]
  }
}
```

## Meal Tracking Endpoints

### POST /api/v1/meals/log
Log a meal.

**Headers:**
- Authorization: Bearer <access_token>

**Request Body:**
```json
{
  "date": "date (optional, defaults to today)",
  "meal_type": "breakfast|lunch|dinner|snack (required)",
  "foods": [
    {
      "food_id": "uuid",
      "quantity": "number (grams)"
    }
  ]
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "user_id": "uuid",
    "date": "date",
    "meal_type": "meal_type",
    "food_items": [...],
    "total_calories": "number",
    "total_protein": "number",
    "total_carbs": "number",
    "total_fat": "number"
  }
}
```

### GET /api/v1/meals
Get meal logs for user.

**Query Parameters:**
- date: "date (optional)"
- week_start: "date (optional)"
- page: "integer (default: 1)"
- per_page: "integer (default: 20)"

## Water Tracking Endpoints

### POST /api/v1/water
Log water intake.

**Headers:**
- Authorization: Bearer <access_token>

**Request Body:**
```json
{
  "amount_ml": "number (required)",
  "date": "date (optional, defaults to today)"
}
```

### GET /api/v1/water
Get water intake summary.

**Query Parameters:**
- date: "date (optional)"
- days: "integer (optional, last N days)"

## Weight Tracking Endpoints

### POST /api/v1/weight
Log weight.

**Headers:**
- Authorization: Bearer <access_token>

**Request Body:**
```json
{
  "weight": "number (kg, required)",
  "date": "date (optional, defaults to today)",
  "notes": "string (optional)"
}
```

### GET /api/v1/weight
Get weight history.

**Query Parameters:**
- start_date: "date (optional)"
- end_date: "date (optional)"
- page: "integer (default: 1)"
- per_page: "integer (default: 30)"

## Recipe Endpoints

### POST /api/v1/recipes
Create a new recipe.

**Headers:**
- Authorization: Bearer <access_token>

**Request Body:**
```json
{
  "name": "string (required)",
  "description": "string (optional)",
  "cuisine_type": "north_indian|south_indian|... (optional)",
  "ingredients": [
    {
      "food_id": "uuid",
      "quantity": "number (grams)"
    }
  ],
  "instructions": "string (required)",
  "servings": "integer (optional)",
  "prep_time_minutes": "integer (optional)"
}
```

### GET /api/v1/recipes
Get all recipes.

**Query Parameters:**
- search: "string (optional)"
- cuisine: "string (optional)"
- page: "integer (default: 1)"
- per_page: "integer (default: 20)"

## Grocery List Endpoints

### GET /api/v1/grocery-lists
Get grocery list (from latest diet plan).

**Headers:**
- Authorization: Bearer <access_token>

**Response:**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "name": "string",
        "quantity": "number",
        "unit": "string",
        "estimated_price": "number",
        "category": "string"
      }
    ],
    "total_estimated_price": "number"
  }
}
```

## Progress Report Endpoints

### GET /api/v1/reports/progress
Get progress summary.

**Headers:**
- Authorization: Bearer <access_token>

**Query Parameters:**
- period: "week|month|year (optional, default: month)"
- comparison: "true (optional)"

**Response:**
```json
{
  "success": true,
  "data": {
    "weight_history": [...],
    "calorie_intake": [...],
    "water_intake": [...],
    "meal_consistency": "number (0-100)",
    "progress_towards_goal": "number (percentage)"
  }
}
```

## Notification Endpoints

### GET /api/v1/notifications
Get user notifications.

**Headers:**
- Authorization: Bearer <access_token>

**Query Parameters:**
- read: "boolean (optional)"
- page: "integer (default: 1)"
- per_page: "integer (default: 20)"

### POST /api/v1/notifications
Mark notification as read.

**Request Body:**
```json
{
  "notification_id": "uuid (required)"
}
```

## Admin Endpoints (Admin role only)

### GET /api/v1/admin/users
Get all users (paginated).

**Query Parameters:**
- role: "user|trainer|admin (optional)"
- is_active: "boolean (optional)"
- search: "string (optional)"
- page: "integer"
- per_page: "integer"

### GET /api/v1/admin/users/{user_id}
Get specific user details.

### PATCH /api/v1/admin/users/{user_id}/role
Update user role.

**Request Body:**
```json
{
  "role": "user|trainer|admin (required)"
}
```

### DELETE /api/v1/admin/users/{user_id}
Delete user (soft delete).

## Error Response Format
All errors follow this format:
```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "Human readable message",
    "details": { ...additional info... }
  },
  "timestamp": "datetime"
}
```

## Common Error Codes
- AUTH_INVALID_CREDENTIALS - Invalid email or password
- AUTH_TOKEN_EXPIRED - Token has expired
- AUTH_TOKEN_INVALID - Invalid token format
- AUTH_TOKEN_REVOKED - Token has been revoked
- USER_NOT_FOUND - User doesn't exist
- VALIDATION_ERROR - Request validation failed
- PERMISSION_DENIED - User lacks required permission
- RESOURCE_NOT_FOUND - Requested resource doesn't exist
- RATE_LIMITED - Too many requests
- INTERNAL_ERROR - Server error