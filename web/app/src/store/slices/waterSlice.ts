import { createSlice, PayloadAction, createAsyncThunk } from '@reduxjs/toolkit'
import api from '@/api/api'
import { WaterLog, WaterLogCreateRequest } from '@/types'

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
      const response = await api.get<APIResponse<WaterLog[]>>('/water/history', {
        params: { user_id: userId },
      })
      return response.data.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to fetch water logs')
    }
  }
)

export const logWater = createAsyncThunk(
  'water/logWater',
  async (data: WaterLogCreateRequest & { user_id: string }, { rejectWithValue }) => {
    try {
      const response = await api.post<APIResponse<WaterLog>>('/water', data)
      return response.data.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to log water')
    }
  }
)

export const fetchTodayWater = createAsyncThunk(
  'water/fetchToday',
  async (userId: string, { rejectWithValue }) => {
    try {
      const response = await api.get<APIResponse<WaterLog>>('/water/today', {
        params: { user_id: userId },
      })
      return response.data.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to fetch today water')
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
      .addCase(fetchTodayWater.fulfilled, (state, action) => {
        state.today = action.payload
      })
  },
})

export const { clearWaterError, setTodayWater } = waterSlice.actions
export default waterSlice.reducer
