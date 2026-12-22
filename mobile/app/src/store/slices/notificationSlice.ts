import { createSlice, createAsyncThunk, PayloadAction } from '@reduxjs/toolkit'
import { api } from '@/api/api'
import { Notification } from '@/types'

interface NotificationState {
  items: Notification[]
  unreadCount: number
  isLoading: boolean
  error: string | null
}

const initialState: NotificationState = {
  items: [],
  unreadCount: 0,
  isLoading: false,
  error: null,
}

export const fetchNotifications = createAsyncThunk(
  'notifications/fetch',
  async (_, { rejectWithValue }) => {
    try {
      const response = await api.get('/notifications')
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch notifications')
    }
  }
)

export const markNotificationsRead = createAsyncThunk(
  'notifications/markRead',
  async (ids: string[], { rejectWithValue }) => {
    try {
      await api.post('/notifications/mark-read', { ids })
      return ids
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to mark notifications read')
    }
  }
)

const notificationSlice = createSlice({
  name: 'notification',
  initialState,
  reducers: {
    setNotifications: (state, action: PayloadAction<Notification[]>) => {
      state.items = action.payload
      state.unreadCount = action.payload.filter((n) => !n.read).length
    },
    markAsRead: (state, action: PayloadAction<string>) => {
      const item = state.items.find((n) => n.id === action.payload)
      if (item && !item.read) {
        item.read = true
        state.unreadCount = Math.max(0, state.unreadCount - 1)
      }
    },
    clearError: (state) => {
      state.error = null
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(fetchNotifications.fulfilled, (state, action) => {
        state.items = action.payload
        state.unreadCount = action.payload.filter((n) => !n.read).length
      })
      .addCase(markNotificationsRead.fulfilled, (state, action) => {
        action.payload.forEach((id: string) => {
          const item = state.items.find((n) => n.id === id)
          if (item && !item.read) {
            item.read = true
            state.unreadCount = Math.max(0, state.unreadCount - 1)
          }
        })
      })
  },
})

export const { setNotifications, markAsRead, clearError } = notificationSlice.actions
export default notificationSlice.reducer
