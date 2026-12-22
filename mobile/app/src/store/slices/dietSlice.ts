import { createSlice, createAsyncThunk, PayloadAction } from '@reduxjs/toolkit'
import { api } from '@/api/api'
import { DietPlan } from '@/types'

interface DietState {
  plans: DietPlan[]
  currentPlan: DietPlan | null
  isLoading: boolean
  error: string | null
}

const initialState: DietState = {
  plans: [],
  currentPlan: null,
  isLoading: false,
  error: null,
}

export const fetchDietPlans = createAsyncThunk(
  'diet/fetchPlans',
  async (_, { rejectWithValue }) => {
    try {
      const response = await api.get('/diet-plans')
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch diet plans')
    }
  }
)

export const createDietPlan = createAsyncThunk(
  'diet/createPlan',
  async (data: any, { rejectWithValue }) => {
    try {
      const response = await api.post('/diet-plans', data)
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to create diet plan')
    }
  }
)

export const generateDietPlan = createAsyncThunk(
  'diet/generatePlan',
  async (data: any, { rejectWithValue }) => {
    try {
      const response = await api.post('/diet-plans/generate', data)
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to generate diet plan')
    }
  }
)

export const deleteDietPlan = createAsyncThunk(
  'diet/deletePlan',
  async (id: string, { rejectWithValue }) => {
    try {
      await api.delete(`/diet-plans/${id}`)
      return id
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to delete diet plan')
    }
  }
)

const dietSlice = createSlice({
  name: 'diet',
  initialState,
  reducers: {
    setCurrentPlan: (state, action: PayloadAction<DietPlan | null>) => {
      state.currentPlan = action.payload
    },
    clearError: (state) => {
      state.error = null
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(fetchDietPlans.fulfilled, (state, action) => {
        state.plans = action.payload
      })
      .addCase(createDietPlan.fulfilled, (state, action) => {
        state.plans.push(action.payload)
      })
      .addCase(deleteDietPlan.fulfilled, (state, action) => {
        state.plans = state.plans.filter((p) => p.id !== action.payload)
      })
  },
})

export const { setCurrentPlan, clearError } = dietSlice.actions
export default dietSlice.reducer
