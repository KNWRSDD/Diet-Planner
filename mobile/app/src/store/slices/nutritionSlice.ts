import { createSlice, createAsyncThunk, PayloadAction } from '@reduxjs/toolkit'
import { api } from '@/api/api'
import { NutritionCalculationFormData } from '@/utils/validation'
import { NutritionCalculationResponse } from '@/types'

interface NutritionState {
  calculation: NutritionCalculationResponse | null
  isLoading: boolean
  error: string | null
}

const initialState: NutritionState = {
  calculation: null,
  isLoading: false,
  error: null,
}

export const calculateNutrition = createAsyncThunk(
  'nutrition/calculate',
  async (data: NutritionCalculationFormData, { rejectWithValue }) => {
    try {
      const response = await api.post('/nutrition/calculate', data)
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Calculation failed')
    }
  }
)

export const saveNutritionGoal = createAsyncThunk(
  'nutrition/saveGoal',
  async (data: NutritionCalculationFormData, { rejectWithValue }) => {
    try {
      const response = await api.post('/nutrition/goals', data)
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to save goal')
    }
  }
)

const nutritionSlice = createSlice({
  name: 'nutrition',
  initialState,
  reducers: {
    clearCalculation: (state) => {
      state.calculation = null
    },
    clearError: (state) => {
      state.error = null
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(calculateNutrition.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(calculateNutrition.fulfilled, (state, action) => {
        state.isLoading = false
        state.calculation = action.payload
      })
      .addCase(calculateNutrition.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload as string
      })
  },
})

export const { clearCalculation, clearError } = nutritionSlice.actions
export default nutritionSlice.reducer
