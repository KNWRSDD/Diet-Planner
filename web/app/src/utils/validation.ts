import { z } from 'zod'

export const loginSchema = z.object({
  email: z.string().email('Invalid email address'),
  password: z.string().min(8, 'Password must be at least 8 characters'),
})

export const registerSchema = z.object({
  email: z.string().email('Invalid email address'),
  username: z.string().min(3, 'Username must be at least 3 characters').max(50, 'Username must be at most 50 characters'),
  password: z.string().min(8, 'Password must be at least 8 characters'),
  confirm_password: z.string(),
  first_name: z.string().optional(),
  last_name: z.string().optional(),
  gender: z.enum(['male', 'female', 'other', 'not_specified']).optional(),
}).refine((data) => data.password === data.confirm_password, {
  message: 'Passwords do not match',
  path: ['confirm_password'],
})

export const profileUpdateSchema = z.object({
  first_name: z.string().optional(),
  last_name: z.string().optional(),
  height: z.number().positive().optional(),
  weight: z.number().positive().optional(),
  age: z.number().int().positive().optional(),
  activity_level: z.enum(['sedentary', 'light', 'moderate', 'active', 'very_active']).optional(),
  goal_type: z.enum(['weight_loss', 'muscle_gain', 'maintenance', 'health_focus']).optional(),
})

export const nutritionCalculationSchema = z.object({
  weight: z.number().positive(),
  height: z.number().positive(),
  age: z.number().int().positive(),
  gender: z.enum(['male', 'female', 'other']),
  activity_level: z.enum(['sedentary', 'light', 'moderate', 'active', 'very_active']),
  goal_type: z.enum(['weight_loss', 'muscle_gain', 'maintenance', 'health_focus']),
  desired_weight: z.number().positive().optional(),
  duration_weeks: z.number().int().positive().optional(),
})

export const mealLogSchema = z.object({
  date: z.string().optional(),
  meal_type: z.enum(['breakfast', 'lunch', 'dinner', 'snack', 'dessert']),
  foods: z.array(z.object({
    food_id: z.string().uuid(),
    quantity: z.number().positive(),
  })),
  notes: z.string().optional(),
})

export const waterLogSchema = z.object({
  amount_ml: z.number().positive(),
  date: z.string().optional(),
})

export const weightLogSchema = z.object({
  weight: z.number().positive(),
  date: z.string().optional(),
  notes: z.string().optional(),
})

export const recipeSchema = z.object({
  name: z.string().min(1, 'Recipe name is required'),
  description: z.string().optional(),
  cuisine_type: z.string().optional(),
  ingredients: z.array(z.object({
    food_id: z.string().uuid().optional(),
    quantity: z.number().positive(),
  })).min(1, 'At least one ingredient is required'),
  instructions: z.string().min(1, 'Instructions are required'),
  servings: z.number().int().positive().optional(),
  prep_time_minutes: z.number().int().positive().optional(),
})

export type LoginFormData = z.infer<typeof loginSchema>
export type RegisterFormData = z.infer<typeof registerSchema>
export type ProfileUpdateFormData = z.infer<typeof profileUpdateSchema>
export type NutritionCalculationFormData = z.infer<typeof nutritionCalculationSchema>
export type MealLogFormData = z.infer<typeof mealLogSchema>
export type WaterLogFormData = z.infer<typeof waterLogSchema>
export type WeightLogFormData = z.infer<typeof weightLogSchema>
export type RecipeFormData = z.infer<typeof recipeSchema>
