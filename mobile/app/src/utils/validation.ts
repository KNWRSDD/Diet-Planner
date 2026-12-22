import { z } from 'zod'

export const loginSchema = z.object({
  email: z.string().email('Invalid email address'),
  password: z.string().min(6, 'Password must be at least 6 characters'),
})

export const registerSchema = z
  .object({
    username: z.string().min(3, 'Username must be at least 3 characters'),
    email: z.string().email('Invalid email address'),
    password: z.string().min(6, 'Password must be at least 6 characters'),
    confirm_password: z.string().min(6, 'Password must be at least 6 characters'),
    first_name: z.string().optional(),
    last_name: z.string().optional(),
  })
  .refine((data) => data.password === data.confirm_password, {
    message: 'Passwords do not match',
    path: ['confirm_password'],
  })

export const profileUpdateSchema = z.object({
  first_name: z.string().min(1, 'First name is required'),
  last_name: z.string().min(1, 'Last name is required'),
  height: z.number().positive('Height must be positive').optional(),
  weight: z.number().positive('Weight must be positive').optional(),
  age: z.number().min(1).max(120).optional(),
  activity_level: z.enum(['sedentary', 'light', 'moderate', 'active', 'very_active']).optional(),
  goal_type: z.enum(['weight_loss', 'muscle_gain', 'maintenance', 'health_focus']).optional(),
})

export const nutritionCalculationSchema = z.object({
  weight: z.number().positive('Weight must be positive'),
  height: z.number().positive('Height must be positive'),
  age: z.number().min(1).max(120),
  gender: z.enum(['male', 'female', 'other']),
  activity_level: z.enum(['sedentary', 'light', 'moderate', 'active', 'very_active']),
  goal_type: z.enum(['weight_loss', 'muscle_gain', 'maintenance', 'health_focus']),
})

export const mealLogSchema = z.object({
  meal_type: z.enum(['breakfast', 'lunch', 'dinner', 'snack']),
  food_items: z.array(z.string()).min(1, 'At least one food item is required'),
  notes: z.string().optional(),
})

export const waterLogSchema = z.object({
  amount_ml: z.number().positive('Amount must be positive'),
  notes: z.string().optional(),
})

export const weightLogSchema = z.object({
  weight: z.number().positive('Weight must be positive'),
  notes: z.string().optional(),
})

export const recipeSchema = z.object({
  name: z.string().min(1, 'Recipe name is required'),
  description: z.string().optional(),
  servings: z.number().min(1, 'Servings must be at least 1'),
  total_time_minutes: z.number().min(1, 'Time must be at least 1 minute'),
  is_vegetarian: z.boolean(),
})

export const groceryItemSchema = z.object({
  name: z.string().min(1, 'Item name is required'),
  quantity: z.number().positive('Quantity must be positive'),
  unit: z.string().optional(),
  category: z.string().optional(),
  estimated_price: z.number().positive().optional(),
})

export type LoginFormData = z.infer<typeof loginSchema>
export type RegisterFormData = z.infer<typeof registerSchema>
export type ProfileUpdateFormData = z.infer<typeof profileUpdateSchema>
export type NutritionCalculationFormData = z.infer<typeof nutritionCalculationSchema>
export type MealLogFormData = z.infer<typeof mealLogSchema>
export type WaterLogFormData = z.infer<typeof waterLogSchema>
export type WeightLogFormData = z.infer<typeof weightLogSchema>
export type RecipeFormData = z.infer<typeof recipeSchema>
export type GroceryItemFormData = z.infer<typeof groceryItemSchema>
