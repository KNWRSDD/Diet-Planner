# Diet Planner API Specification v1

This document defines the REST API contracts that both Web and Mobile backends must implement identically.

## Base URL
- Web Backend: `http://localhost:8000/api/v1`
- Mobile Backend: `http://localhost:8001/api/v1`

## Authentication

### POST /auth/register
Register a new user.

**Request Body:**
```json
{
  "email": "string",
  "username": "string",
  "password": "string",
  "first_name": "string",
  "last_name": "string"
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

### POST /auth/login
Authenticate user and receive tokens.

**Request Body:**
```json
{
  "email": "string",
  "password": "string"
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
      "role": "user"
    }
  }
}
```

### POST /auth/refresh
Refresh access token.

**Request Body:**
```json
{
  "refresh_token": "jwt_string"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "access_token": "jwt_string",
    "refresh_token": "jwt_string",
    "token_type": "bearer",
    "expires_in": 3600
  }
}
```

### POST /auth/logout
Logout user and revoke tokens.

**Headers:**
- Authorization: Bearer <access_token>

**Response:**
```json
{
  "success": true,
  "message": "Logged out successfully"
}
```

## Users

### GET /users/me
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
    "role": "user|trainer|admin",
    "is_active": true
  }
}
```

### PUT /users/me
Update current user profile.

**Headers:**
- Authorization: Bearer <access_token>

**Request Body:**
```json
{
  "username": "string",
  "first_name": "string",
  "last_name": "string"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Profile updated successfully",
  "data": {
    "id": "uuid",
    "email": "string",
    "username": "string",
    "first_name": "string",
    "last_name": "string"
  }
}
```

## Nutrition Calculator

### POST /nutrition/calculate
Calculate daily nutrition goals.

**Headers:**
- Authorization: Bearer <access_token>

**Request Body:**
```json
{
  "age": 25,
  "gender": "male|female|other|not_specified",
  "height": 175.0,
  "weight": 70.0,
  "activity_level": "sedentary|light|moderate|active|very_active",
  "goal_type": "weight_loss|muscle_gain|maintenance|health_focus",
  "desired_weight": 65.0,
  "duration_weeks": 12
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "calories": 2000.0,
    "protein": 150.0,
    "carbs": 200.0,
    "fat": 70.0,
    "fiber": 25.0
  }
}
```

## Food Database

### GET /foods
Search food items.

**Headers:**
- Authorization: Bearer <access_token>

**Query Parameters:**
- search: string (optional)
- cuisine: north_indian|south_indian|east_indian|west_indian|gujarati|punjabi|maharashtrian|bengali|kerala|orissa|delhi|mumbai (optional)
- page: integer (default: 1)
- per_page: integer (default: 20)

**Response:**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": "string",
        "name": "string",
        "serving_size": 100.0,
        "calories": 150.0,
        "protein": 5.0,
        "carbs": 20.0,
        "fat": 3.0,
        "fiber": 2.0,
        "sugar": 3.0,
        "sodium": 200.0,
        "calcium": 50.0,
        "iron": 2.0,
        "vitamin_c": 10.0,
        "cuisine_type": "north_indian",
        "is_indian_food": true
      }
    ],
    "total": 100,
    "page": 1,
    "per_page": 20,
    "has_next": true,
    "has_prev": false
  }
}
```

### GET /foods/{food_id}
Get specific food item.

**Headers:**
- Authorization: Bearer <access_token>

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "string",
    "name": "string",
    "serving_size": 100.0,
    "calories": 150.0,
    "protein": 5.0,
    "carbs": 20.0,
    "fat": 3.0,
    "fiber": 2.0,
    "sugar": 3.0,
    "sodium": 200.0,
    "calcium": 50.0,
    "iron": 2.0,
    "vitamin_c": 10.0,
    "cuisine_type": "north_indian",
    "is_indian_food": true
  }
}
```

## Diet Planning

### POST /diet-plans
Create automatic diet plan.

**Headers:**
- Authorization: Bearer <access_token>

**Request Body:**
```json
{
  "nutrition_goal": {
    "age": 25,
    "gender": "male",
    "height": 175.0,
    "weight": 70.0,
    "activity_level": "moderate",
    "goal_type": "weight_loss",
    "desired_weight": 65.0,
    "duration_weeks": 12
  },
  "preferred_cuisines": ["north_indian", "punjabi"],
  "meal_frequency": "three_times_daily",
  "allergies": ["nuts"],
  "dietary_restrictions": ["gluten"],
  "budget_range": [100, 500]
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "plan_id": "uuid",
    "user_id": "uuid",
    "generated_date": "2024-01-15T10:00:00Z",
    "calories": 1800.0,
    "meals": [
      {
        "meal_type": "breakfast",
        "foods": [...],
        "total_calories": 400,
        "total_protein": 25,
        "total_carbs": 50,
        "total_fat": 10
      }
    ],
    "nutrition_summary": {
      "calories": 1800.0,
      "protein": 120.0,
      "carbs": 180.0,
      "fat": 60.0,
      "fiber": 30.0
    },
    "shopping_list": [
      {"name": "Chicken", "quantity": "500g", "unit": "g"},
      {"name": "Rice", "quantity": "1kg", "unit": "kg"}
    ],
    "grocery_list": [
      {"name": "Chicken", "estimated_price": 300, "store": "Local Market"},
      {"name": "Rice", "estimated_price": 150, "store": "Local Market"}
    ]
  }
}
```

### GET /diet-plans
Get all diet plans for current user.

**Headers:**
- Authorization: Bearer <access_token>

**Response:**
```json
{
  "success": true,
  "data": {
    "items": [...],
    "total": 1,
    "page": 1,
    "per_page": 20,
    "has_next": false,
    "has_prev": false
  }
}
```

### GET /diet-plans/{plan_id}
Get specific diet plan.

**Headers:**
- Authorization: Bearer <access_token>

**Response:**
```json
{
  "success": true,
  "data": {...}
}
```

### DELETE /diet-plans/{plan_id}
Delete diet plan.

**Headers:**
- Authorization: Bearer <access_token>

**Response:**
```json
{
  "success": true,
  "message": "Diet plan deleted successfully"
}
```

## Meal Tracking

### POST /meals/log
Log a meal.

**Headers:**
- Authorization: Bearer <access_token>

**Request Body:**
```json
{
  "meal_type": "breakfast|lunch|dinner|snack|dessert",
  "food_items": [
    {
      "food_id": "string",
      "name": "string",
      "quantity": 200,
      "unit": "g",
      "serving_size": 100,
      "calories": 150,
      "protein": 5,
      "carbs": 20,
      "fat": 3,
      "fiber": 2,
      "sugar": 3,
      "sodium": 200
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
    "date": "2024-01-15T10:00:00Z",
    "meal_type": "breakfast",
    "food_items": [...],
    "total_calories": 300,
    "total_protein": 10,
    "total_carbs": 40,
    "total_fat": 6
  }
}
```

### GET /meals
Get meal logs (with date filtering).

**Headers:**
- Authorization: Bearer <access_token>

**Query Parameters:**
- start_date: string (YYYY-MM-DD, optional)
- end_date: string (YYYY-MM-DD, optional)
- meal_type: breakfast|lunch|dinner|snack|dessert (optional)
- page: integer (default: 1)
- per_page: integer (default: 20)

**Response:**
```json
{
  "success": true,
  "data": {
    "items": [...],
    "total": 10,
    "page": 1,
    "per_page": 20,
    "has_next": true,
    "has_prev": false
  }
}
```

### GET /meals/today
Get today's meal summary.

**Headers:**
- Authorization: Bearer <access_token>

**Response:**
```json
{
  "success": true,
  "data": {
    "date": "2024-01-15",
    "meals": [...],
    "total_calories": 1800,
    "total_protein": 120,
    "total_carbs": 180,
    "total_fat": 60
  }
}
```

## Water Tracking

### POST /water
Log water intake.

**Headers:**
- Authorization: Bearer <access_token>

**Request Body:**
```json
{
  "amount_ml": 500
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "date": "2024-01-15",
    "total_ml": 2500,
    "goal_ml": 3000
  }
}
```

### GET /water
Get water intake summary.

**Headers:**
- Authorization: Bearer <access_token>

**Query Parameters:**
- start_date: string (YYYY-MM-DD, optional)
- end_date: string (YYYY-MM-DD, optional)

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "date": "2024-01-15",
      "total_ml": 2500
    }
  ]
}
```

### GET /water/today
Get today's water intake.

**Headers:**
- Authorization: Bearer <access_token>

**Response:**
```json
{
  "success": true,
  "data": {
    "date": "2024-01-15",
    "total_ml": 2500,
    "goal_ml": 3000
  }
}
```

## Weight Tracking

### POST /weight
Add weight entry.

**Headers:**
- Authorization: Bearer <access_token>

**Request Body:**
```json
{
  "weight": 70.0,
  "notes": "Feeling good"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "user_id": "uuid",
    "date": "2024-01-15T00:00:00Z",
    "weight": 70.0,
    "notes": "Feeling good"
  }
}
```

### GET /weight/history
Get weight history.

**Headers:**
- Authorization: Bearer <access_token>

**Query Parameters:**
- start_date: string (YYYY-MM-DD, optional)
- end_date: string (YYYY-MM-DD, optional)
- page: integer (default: 1)
- per_page: integer (default: 30)

**Response:**
```json
{
  "success": true,
  "data": {
    "items": [...],
    "total": 30,
    "page": 1,
    "per_page": 30,
    "has_next": true,
    "has_prev": false
  }
}
```

### GET /weight/today
Get today's weight.

**Headers:**
- Authorization: Bearer <access_token>

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "user_id": "uuid",
    "date": "2024-01-15",
    "weight": 70.0,
    "notes": "Feeling good"
  }
}
```

## Trainer Management

### POST /trainers/profile
Create trainer profile.

**Headers:**
- Authorization: Bearer <access_token>

**Request Body:**
```json
{
  "specialization": ["weight_loss", "muscle_gain"],
  "experience_years": 5,
  "certifications": ["NASM", "ACE"],
  "bio": "Certified trainer with 5 years experience...",
  "hourly_rate": 500.0
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "trainer_id": "uuid",
    "user_id": "uuid",
    "specialization": ["weight_loss"],
    "experience_years": 5,
    "certifications": ["NASM"],
    "bio": "string",
    "hourly_rate": 500.0
  }
}
```

### GET /trainers
Search/trainors.

**Headers:**
- Authorization: Bearer <access_token>

**Query Parameters:**
- specialization: string (optional)
- search: string (optional)
- page: integer (default: 1)
- per_page: integer (default: 20)

**Response:**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "trainer_id": "uuid",
        "user_id": "uuid",
        "username": "string",
        "email": "string",
        "specialization": ["weight_loss"],
        "experience_years": 5,
        "certifications": ["NASM"],
        "bio": "string",
        "hourly_rate": 500.0
      }
    ],
    "total": 10,
    "page": 1,
    "per_page": 20,
    "has_next": true,
    "has_prev": false
  }
}
```

### POST /trainers/assign
Assign client to trainer.

**Headers:**
- Authorization: Bearer <access_token> (as trainer)

**Request Body:**
```json
{
  "client_email": "client@example.com",
  "plan": "Premium Diet Plan"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Client assigned successfully",
  "data": {
    "client_id": "uuid",
    "user_id": "uuid",
    "assigned_trainer_id": "uuid",
    "plan": "Premium Diet Plan",
    "goals": [],
    "medical_conditions": []
  }
}
```

### GET /trainers/clients
Get all clients assigned to trainer.

**Headers:**
- Authorization: Bearer <access_token> (as trainer)

**Response:**
```json
{
  "success": true,
  "data": {
    "items": [...],
    "total": 10,
    "page": 1,
    "per_page": 20,
    "has_next": true,
    "has_prev": false
  }
}
```

## Recipes

### POST /recipes
Create recipe.

**Headers:**
- Authorization: Bearer <access_token>

**Request Body:**
```json
{
  "name": "Chicken Curry",
  "description": "A delicious chicken curry",
  "ingredients": [
    {
      "food_id": "string",
      "name": "Chicken",
      "quantity": 500,
      "unit": "g"
    }
  ],
  "instructions": "1. Marinate chicken...",
  "prep_time_minutes": 30,
  "cook_time_minutes": 45,
  "servings": 4,
  "cuisine_type": "north_indian"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "uuid",
    "user_id": "uuid",
    "name": "Chicken Curry",
    "description": "string",
    "ingredients": [...],
    "instructions": "string",
    "prep_time_minutes": 30,
    "cook_time_minutes": 45,
    "servings": 4,
    "cuisine_type": "north_indian",
    "nutrition": {...}
  }
}
```

### GET /recipes
Get recipes.

**Headers:**
- Authorization: Bearer <access_token>

**Query Parameters:**
- search: string (optional)
- cuisine: north_indian|... (optional)
- page: integer (default: 1)
- per_page: integer (default: 20)

**Response:**
```json
{
  "success": true,
  "data": {
    "items": [...],
    "total": 50,
    "page": 1,
    "per_page": 20,
    "has_next": true,
    "has_prev": false
  }
}
```

### GET /recipes/{recipe_id}
Get specific recipe.

**Headers:**
- Authorization: Bearer <access_token>

**Response:**
```json
{
  "success": true,
  "data": {...}
}
```

### DELETE /recipes/{recipe_id}
Delete recipe.

**Headers:**
- Authorization: Bearer <access_token>

**Response:**
```json
{
  "success": true,
  "message": "Recipe deleted successfully"
}
```

## Grocery Lists

### GET /groceries
Get grocery list for a diet plan.

**Headers:**
- Authorization: Bearer <access_token>

**Query Parameters:**
- plan_id: string (optional, if not provided, uses most recent plan)

**Response:**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "name": "Chicken",
        "quantity": 500,
        "unit": "g",
        "estimated_price": 300,
        "store": "Local Market",
        "purchased": false
      }
    ]
  }
}
```

### POST /groceries/update
Update grocery items.

**Headers:**
- Authorization: Bearer <access_token>

**Request Body:**
```json
{
  "items": [
    {
      "name": "Chicken",
      "quantity": 600,
      "unit": "g",
      "estimated_price": 360,
      "store": "Local Market",
      "purchased": true
    }
  ]
}
```

**Response:**
```json
{
  "success": true,
  "message": "Grocery list updated"
}
```

## Progress Reports

### GET /reports/progress
Get progress reports.

**Headers:**
- Authorization: Bearer <access_token>

**Query Parameters:**
- start_date: string (YYYY-MM-DD, optional)
- end_date: string (YYYY-MM-DD, optional)

**Response:**
```json
{
  "success": true,
  "data": {
    "weight_history": [...],
    "calorie_intake": [...],
    "water_intake": [...],
    "meal_compliance": 0.85
  }
}
```

### GET /reports/nutrition
Get nutrition summary.

**Headers:**
- Authorization: Bearer <access_token>

**Query Parameters:**
- start_date: string (YYYY-MM-DD, optional)
- end_date: string (YYYY-MM-DD, optional)

**Response:**
```json
{
  "success": true,
  "data": {
    "avg_daily_calories": 1800,
    "avg_daily_protein": 120,
    "avg_daily_carbs": 180,
    "avg_daily_fat": 60,
    "protein_percentage": 27,
    "carb_percentage": 40,
    "fat_percentage": 33
  }
}
```

## Notifications

### GET /notifications
Get notifications.

**Headers:**
- Authorization: Bearer <access_token>

**Query Parameters:**
- read: boolean (optional)
- page: integer (default: 1)
- per_page: integer (default: 20)

**Response:**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "id": "uuid",
        "user_id": "uuid",
        "title": "Water Reminder",
        "message": "Time to drink water!",
        "type": "water_reminder",
        "read": false,
        "created_at": "2024-01-15T09:00:00Z"
      }
    ],
    "total": 10,
    "page": 1,
    "per_page": 20,
    "has_next": true,
    "has_prev": false
  }
}
```

### POST /notifications/mark-read
Mark notifications as read.

**Headers:**
- Authorization: Bearer <access_token>

**Request Body:**
```json
{
  "notification_ids": ["uuid1", "uuid2"]
}
```

**Response:**
```json
{
  "success": true,
  "message": "Notifications marked as read"
}
```

## Admin

### GET /admin/users
Get all users (admin only).

**Headers:**
- Authorization: Bearer <access_token>

**Query Parameters:**
- role: user|trainer|admin (optional)
- active: boolean (optional)
- page: integer (default: 1)
- per_page: integer (default: 50)

**Response:**
```json
{
  "success": true,
  "data": {
    "items": [...],
    "total": 100,
    "page": 1,
    "per_page": 50,
    "has_next": true,
    "has_prev": false
  }
}
```

### GET /admin/stats
Get system statistics (admin only).

**Headers:**
- Authorization: Bearer <access_token>

**Response:**
```json
{
  "success": true,
  "data": {
    "total_users": 1000,
    "total_trainers": 50,
    "total_admins": 5,
    "active_users": 800,
    "diet_plans_generated": 5000
  }
}
```

### DELETE /admin/users/{user_id}
Delete user (admin only).

**Headers:**
- Authorization: Bearer <access_token>

**Response:**
```json
{
  "success": true,
  "message": "User deleted successfully"
}
```

## Error Responses

All endpoints may return the following error response:

```json
{
  "success": false,
  "error": {
    "code": "AUTHENTICATION_ERROR",
    "message": "Invalid credentials",
    "details": {
      "field": "email",
      "value": "invalid@example.com"
    }
  },
  "timestamp": "2024-01-15T10:00:00Z"
}
```

## Error Codes

- `VALIDATION_ERROR`: Request validation failed
- `AUTHENTICATION_ERROR`: Authentication failed
- `AUTHORIZATION_ERROR`: Insufficient permissions
- `NOT_FOUND`: Resource not found
- `ALREADY_EXISTS`: Resource already exists
- `INTERNAL_ERROR`: Internal server error
- `RATE_LIMITED`: Too many requests