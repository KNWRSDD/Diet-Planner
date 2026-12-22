// API Types for Diet Planner Web Frontend

export interface User {
  id: string
  email: string
  username: string
  first_name?: string
  last_name?: string
  gender?: string
  height?: number
  weight?: number
  age?: number
  activity_level?: string
  goal_type?: string
  role: 'user' | 'trainer' | 'admin'
  is_active: boolean
  is_verified: boolean
  created_at?: string
  updated_at?: string
}

export interface AuthTokens {
  access_token: string
  refresh_token: string
  token_type: string
  expires_in: number
}

export interface LoginRequest {
  email: string
  password: string
}

export interface RegisterRequest {
  email: string
  username: string
  password: string
  first_name?: string
  last_name?: string
  gender?: string
}

export interface UserProfileUpdate {
  first_name?: string
  last_name?: string
  height?: number
  weight?: number
  age?: number
  activity_level?: string
  goal_type?: string
}

export interface FoodItem {
  id: string
  name: string
  serving_size: number
  calories: number
  protein: number
  carbs: number
  fat: number
  fiber: number
  sugar: number
  sodium: number
  calcium: number
  iron: number
  vitamin_c: number
  cuisine_type?: string
  is_indian_food: boolean
  is_vegetarian: boolean
  is_vegan: boolean
  searchable_tags?: string
  created_at?: string
  updated_at?: string
}

export interface PaginatedResponse<T> {
  items: T[]
  total: number
  page: number
  per_page: number
  has_next: boolean
  has_prev: boolean
}

export interface NutritionCalculationRequest {
  weight: number
  height: number
  age: number
  gender: string
  activity_level: string
  goal_type: string
  desired_weight?: number
  duration_weeks?: number
}

export interface NutritionCalculationResponse {
  calories: number
  protein: number
  carbs: number
  fat: number
  fiber: number
  bmr?: number
  tdee?: number
}

export interface DietPlan {
  id: string
  user_id: string
  plan_name: string
  total_calories: number
  is_active: boolean
  generated_date?: string
  start_date?: string
  end_date?: string
}

export interface DietPlanCreateRequest {
  goal_type: string
  preferred_cuisines?: string[]
  meal_frequency?: string
  allergies?: string[]
  dietary_restrictions?: string[]
}

export interface MealLog {
  id: string
  user_id: string
  date: string
  meal_type: string
  total_calories: number
  total_protein: number
  total_carbs: number
  total_fat: number
  total_fiber: number
  notes?: string
  is_compliant: string
  created_at?: string
  updated_at?: string
}

export interface MealLogCreateRequest {
  date?: string
  meal_type: string
  foods: Array<{ food_id: string; quantity: number }>
  notes?: string
}

export interface WaterLog {
  id: string
  user_id: string
  date: string
  total_ml: number
  goal_ml: number
}

export interface WaterLogCreateRequest {
  amount_ml: number
  date?: string
}

export interface WeightLog {
  id: string
  user_id: string
  date: string
  weight: number
  notes?: string
  is_milestone: string
  milestone_type?: string
  created_at?: string
  updated_at?: string
}

export interface WeightLogCreateRequest {
  weight: number
  date?: string
  notes?: string
}

export interface Recipe {
  id: string
  user_id: string
  name: string
  description?: string
  prep_time_minutes: number
  cook_time_minutes: number
  total_time_minutes: number
  servings: number
  cuisine_type?: string
  meal_type?: string
  difficulty: string
  is_vegetarian: boolean
  is_vegan: boolean
  is_gluten_free: boolean
  is_dairy_free: boolean
  instructions?: string
  image_url?: string
  searchable_tags?: string
  created_at?: string
  updated_at?: string
}

export interface RecipeCreateRequest {
  name: string
  description?: string
  cuisine_type?: string
  ingredients: Array<{ food_id?: string; quantity: number }>
  instructions: string
  servings?: number
  prep_time_minutes?: number
}

export interface GroceryItem {
  id: string
  diet_plan_id: string
  user_id: string
  name: string
  quantity: number
  unit?: string
  estimated_price?: number
  currency: string
  store?: string
  aisle?: string
  purchased: boolean
  category?: string
  notes?: string
}

export interface Notification {
  id: string
  user_id: string
  title: string
  message: string
  notification_type: string
  read: boolean
  created_at?: string
}

export interface APIError {
  code: string
  message: string
  details?: Record<string, unknown>
}

export interface APIResponse<T = unknown> {
  success: boolean
  message?: string
  data?: T
  errors?: string[]
  timestamp: string
}
