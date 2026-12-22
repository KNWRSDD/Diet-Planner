export interface User {
  id: string
  username: string
  email: string
  role: 'user' | 'trainer' | 'admin'
  first_name?: string
  last_name?: string
  height?: number
  weight?: number
  age?: number
  activity_level?: 'sedentary' | 'light' | 'moderate' | 'active' | 'very_active'
  goal_type?: 'weight_loss' | 'muscle_gain' | 'maintenance' | 'health_focus'
}

export interface AuthTokens {
  access_token: string
  refresh_token: string
  token_type: string
}

export interface LoginRequest {
  email: string
  password: string
}

export interface RegisterRequest {
  username: string
  email: string
  password: string
  first_name?: string
  last_name?: string
}

export interface FoodItem {
  id: string
  name: string
  calories: number
  protein: number
  carbs: number
  fat: number
  fiber?: number
  serving_size: number
  cuisine_type?: string
  is_vegetarian?: boolean
}

export interface NutritionCalculationRequest {
  weight: number
  height: number
  age: number
  gender: 'male' | 'female' | 'other'
  activity_level: 'sedentary' | 'light' | 'moderate' | 'active' | 'very_active'
  goal_type: 'weight_loss' | 'muscle_gain' | 'maintenance' | 'health_focus'
}

export interface NutritionCalculationResponse {
  calories: number
  protein: number
  carbs: number
  fat: number
  fiber?: number
  bmr?: number
  tdee?: number
}

export interface DietPlan {
  id: string
  plan_name: string
  total_calories: number
  is_active: boolean
  created_at: string
}

export interface MealLog {
  id: string
  meal_type: 'breakfast' | 'lunch' | 'dinner' | 'snack'
  total_calories: number
  total_protein: number
  total_carbs: number
  total_fat: number
  date: string
  notes?: string
}

export interface WaterLog {
  id: string
  total_ml: number
  goal_ml: number
  date: string
}

export interface WeightLog {
  id: string
  weight: number
  date: string
  notes?: string
}

export interface Recipe {
  id: string
  name: string
  description?: string
  servings: number
  total_time_minutes: number
  is_vegetarian: boolean
}

export interface GroceryItem {
  id: string
  name: string
  quantity: number
  unit?: string
  category?: string
  estimated_price?: number
  currency?: string
  purchased: boolean
}

export interface Notification {
  id: string
  title: string
  message: string
  notification_type: string
  read: boolean
  created_at?: string
}

export interface APIResponse<T> {
  success: boolean
  data: T
  message?: string
}

export interface PaginatedResponse<T> {
  items: T[]
  total: number
  page: number
  per_page: number
  pages: number
}

export interface APIError {
  status: number
  message: string
  detail?: any
}

export interface TokenPayload {
  sub: string
  role: string
  exp: number
}
