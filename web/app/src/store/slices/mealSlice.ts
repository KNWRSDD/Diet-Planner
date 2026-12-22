import { createSlice, PayloadAction, createAsyncThunk } from '@reduxjs/toolkit'
import api from '@/api/api'
import { MealLog, MealLogCreateRequest } from '@/types'

interface MealState {
  logs: MealLog[]
  todaySummary: any | null
  isLoading: boolean
  error: string | null
}

const initialState: MealState = {
  logs: [],
  todaySummary: null,
  isLoading: false,
  error: null,
}

export const fetchMealLogs = createAsyncThunk(
  'meal/fetchLogs',
  async (userId: string, { rejectWithValue }) => {
    try {
      const response = await api.get<APIResponse<{ items: MealLog[]; total: number }>>('/meals', {
        params: { user_id: userId },
      })
      return response.data.data.items
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to fetch meal logs')
    }
  }
)

export const logMeal = createAsyncThunk(
  'meal/logMeal',
  async (data: MealLogCreateRequest & { user_id: string }, { rejectWithValue }) => {
    try {
      const response = await api.post<APIResponse<MealLog>>('/meals/log', data)
      return response.data.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to log meal')
    }
  }
)

export const fetchTodayMeals = createAsyncThunk(
  'meal/fetchToday',
  async (userId: string, { rejectWithValue }) => {
    try {
      const response = await api.get<APIResponse>('/meals/today', {
        params: { user_id: userId },
      })
      return response.data.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to fetch today meals')
    }
  }
)

const mealSlice = createSlice({
  name: 'meal',
  initialState,
  reducers: {
    clearMealError: (state) => {
      state.error = null
    },
    setTodaySummary: (state, action: PayloadAction<any>) => {
      state.todaySummary = action.payload
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(fetchMealLogs.fulfilled, (state, action) => {
        state.logs = action.payload
      })
      .addCase(logMeal.fulfilled, (state, action) => {
        state.logs.push(action.payload)
      })
  },
})

export const { clearMealError, setTodaySummary } = mealSlice.actions
export default mealSlice.reducer
