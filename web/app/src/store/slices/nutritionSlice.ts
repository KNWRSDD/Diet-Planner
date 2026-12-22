import { createSlice, PayloadAction, createAsyncThunk } from '@reduxjs/toolkit'
import api from '@/api/api'
import { NutritionCalculationRequest, NutritionCalculationResponse } from '@/types'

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
  async (data: NutritionCalculationRequest, { rejectWithValue }) => {
    try {
      const response = await api.post<APIResponse<NutritionCalculationResponse>>('/nutrition/calculate', data)
      return response.data.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Calculation failed')
    }
  }
)

export const saveNutritionGoal = createAsyncThunk(
  'nutrition/saveGoal',
  async (data: NutritionCalculationRequest & { user_id: string }, { rejectWithValue }) => {
    try {
      const response = await api.post<APIResponse>('/nutrition/goal/save', data, {
        params: { user_id: data.user_id },
      })
      return response.data.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to save goal')
    }
  }
)

const nutritionSlice = createSlice({
  name: 'nutrition',
  initialState,
  reducers: {
    clearNutritionCalculation: (state) => {
      state.calculation = null
    },
    clearNutritionError: (state) => {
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

export const { clearNutritionCalculation, clearNutritionError } = nutritionSlice.actions
export default nutritionSlice.reducer
