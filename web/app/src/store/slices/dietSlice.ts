import { createSlice, PayloadAction, createAsyncThunk } from '@reduxjs/toolkit'
import api from '@/api/api'
import { DietPlan, DietPlanCreateRequest } from '@/types'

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
  async (userId: string, { rejectWithValue }) => {
    try {
      const response = await api.get<APIResponse<{ items: DietPlan[]; total: number }>>('/diet-plans', {
        params: { user_id: userId },
      })
      return response.data.data.items
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to fetch diet plans')
    }
  }
)

export const createDietPlan = createAsyncThunk(
  'diet/createPlan',
  async (data: DietPlanCreateRequest & { user_id: string }, { rejectWithValue }) => {
    try {
      const response = await api.post<APIResponse<DietPlan>>('/diet-plans', data)
      return response.data.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to create diet plan')
    }
  }
)

export const generateDietPlan = createAsyncThunk(
  'diet/generatePlan',
  async (data: DietPlanCreateRequest & { user_id: string }, { rejectWithValue }) => {
    try {
      const response = await api.post<APIResponse<DietPlan>>('/diet-plans/generate', data)
      return response.data.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to generate diet plan')
    }
  }
)

export const deleteDietPlan = createAsyncThunk(
  'diet/deletePlan',
  async (planId: string, { rejectWithValue }) => {
    try {
      await api.delete(`/diet-plans/${planId}`)
      return planId
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to delete diet plan')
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
    clearDietError: (state) => {
      state.error = null
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(fetchDietPlans.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(fetchDietPlans.fulfilled, (state, action) => {
        state.isLoading = false
        state.plans = action.payload
      })
      .addCase(fetchDietPlans.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload as string
      })
      .addCase(createDietPlan.fulfilled, (state, action) => {
        state.plans.push(action.payload)
      })
      .addCase(generateDietPlan.fulfilled, (state, action) => {
        state.plans.push(action.payload)
        state.currentPlan = action.payload
      })
      .addCase(deleteDietPlan.fulfilled, (state, action) => {
        state.plans = state.plans.filter((p) => p.id !== action.payload)
      })
  },
})

export const { setCurrentPlan, clearDietError } = dietSlice.actions
export default dietSlice.reducer
