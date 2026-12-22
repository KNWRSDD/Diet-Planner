import { combineReducers } from '@reduxjs/toolkit'
import authReducer from './slices/authSlice'
import userReducer from './slices/userSlice'
import nutritionReducer from './slices/nutritionSlice'
import dietReducer from './slices/dietSlice'
import mealReducer from './slices/mealSlice'
import waterReducer from './slices/waterSlice'
import weightReducer from './slices/weightSlice'
import recipeReducer from './slices/recipeSlice'
import groceryReducer from './slices/grocerySlice'
import notificationReducer from './slices/notificationSlice'
import foodReducer from './slices/foodSlice'

export const rootReducer = combineReducers({
  auth: authReducer,
  user: userReducer,
  nutrition: nutritionReducer,
  diet: dietReducer,
  meal: mealReducer,
  water: waterReducer,
  weight: weightReducer,
  recipe: recipeReducer,
  grocery: groceryReducer,
  notification: notificationReducer,
  food: foodReducer,
})

export type RootState = ReturnType<typeof rootReducer>
