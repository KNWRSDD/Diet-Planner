import { createSlice, createAsyncThunk, PayloadAction } from '@reduxjs/toolkit'
import { api } from '@/api/api'
import { WaterLog } from '@/types'

interface WaterState {
  logs: WaterLog[]
  today: WaterLog | null
  isLoading: boolean
  error: string | null
}

const initialState: WaterState = {
  logs: [],
  today: null,
  isLoading: false,
  error: null,
}

export const fetchWaterLogs = createAsyncThunk(
  'water/fetchLogs',
  async (userId: string, { rejectWithValue }) => {
    try {
      const response = await api.get(`/water?user_id=${userId}`)
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch water logs')
    }
  }
)

export const logWater = createAsyncThunk(
  'water/logWater',
  async (data: any, { rejectWithValue }) => {
    try {
      const response = await api.post('/water', data)
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to log water')
    }
  }
)

export const fetchTodayWater = createAsyncThunk(
  'water/fetchToday',
  async (userId: string, { rejectWithValue }) => {
    try {
      const response = await api.get(`/water/today?user_id=${userId}`)
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch today water')
    }
  }
)

const waterSlice = createSlice({
  name: 'water',
  initialState,
  reducers: {
    clearWaterError: (state) => {
      state.error = null
    },
    setTodayWater: (state, action: PayloadAction<WaterLog | null>) => {
      state.today = action.payload
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(fetchWaterLogs.fulfilled, (state, action) => {
        state.logs = action.payload
      })
      .addCase(logWater.fulfilled, (state, action) => {
        state.logs.push(action.payload)
        state.today = action.payload
      })
  },
})

export const { clearWaterError, setTodayWater } = waterSlice.actions
export default waterSlice.reducer
