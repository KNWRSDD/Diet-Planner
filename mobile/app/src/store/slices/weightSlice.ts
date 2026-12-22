import { createSlice, createAsyncThunk, PayloadAction } from '@reduxjs/toolkit'
import { api } from '@/api/api'
import { WeightLog } from '@/types'

interface WeightState {
  logs: WeightLog[]
  today: WeightLog | null
  isLoading: boolean
  error: string | null
}

const initialState: WeightState = {
  logs: [],
  today: null,
  isLoading: false,
  error: null,
}

export const fetchWeightLogs = createAsyncThunk(
  'weight/fetchLogs',
  async (userId: string, { rejectWithValue }) => {
    try {
      const response = await api.get(`/weight?user_id=${userId}`)
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch weight logs')
    }
  }
)

export const addWeightLog = createAsyncThunk(
  'weight/addLog',
  async (data: any, { rejectWithValue }) => {
    try {
      const response = await api.post('/weight', data)
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to add weight log')
    }
  }
)

export const fetchTodayWeight = createAsyncThunk(
  'weight/fetchToday',
  async (userId: string, { rejectWithValue }) => {
    try {
      const response = await api.get(`/weight/today?user_id=${userId}`)
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch today weight')
    }
  }
)

const weightSlice = createSlice({
  name: 'weight',
  initialState,
  reducers: {
    clearWeightError: (state) => {
      state.error = null
    },
    setTodayWeight: (state, action: PayloadAction<WeightLog | null>) => {
      state.today = action.payload
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(fetchWeightLogs.fulfilled, (state, action) => {
        state.logs = action.payload
      })
      .addCase(addWeightLog.fulfilled, (state, action) => {
        state.logs.push(action.payload)
        state.today = action.payload
      })
  },
})

export const { clearWeightError, setTodayWeight } = weightSlice.actions
export default weightSlice.reducer
