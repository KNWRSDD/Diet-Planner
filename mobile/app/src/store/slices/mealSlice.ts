import { createSlice, createAsyncThunk, PayloadAction } from '@reduxjs/toolkit'
import { api } from '@/api/api'
import { MealLog } from '@/types'

interface MealState {
  logs: MealLog[]
  todaySummary: MealLog | null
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
  'meals/fetchLogs',
  async (userId: string, { rejectWithValue }) => {
    try {
      const response = await api.get(`/meals?user_id=${userId}`)
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch meal logs')
    }
  }
)

export const logMeal = createAsyncThunk(
  'meals/logMeal',
  async (data: any, { rejectWithValue }) => {
    try {
      const response = await api.post('/meals', data)
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to log meal')
    }
  }
)

export const fetchTodayMeals = createAsyncThunk(
  'meals/fetchToday',
  async (userId: string, { rejectWithValue }) => {
    try {
      const response = await api.get(`/meals/today?user_id=${userId}`)
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch today meals')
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
    setTodaySummary: (state, action: PayloadAction<MealLog | null>) => {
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
