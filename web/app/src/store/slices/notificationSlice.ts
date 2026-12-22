import { createSlice, PayloadAction, createAsyncThunk } from '@reduxjs/toolkit'
import api from '@/api/api'
import { Notification } from '@/types'

interface NotificationState {
  items: Notification[]
  isLoading: boolean
  error: string | null
  unreadCount: number
}

const initialState: NotificationState = {
  items: [],
  isLoading: false,
  error: null,
  unreadCount: 0,
}

export const fetchNotifications = createAsyncThunk(
  'notification/fetchNotifications',
  async (userId: string, { rejectWithValue }) => {
    try {
      const response = await api.get<APIResponse<{ items: Notification[]; total: number }>>('/notifications', {
        params: { user_id: userId },
      })
      return response.data.data.items
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to fetch notifications')
    }
  }
)

export const markNotificationsRead = createAsyncThunk(
  'notification/markRead',
  async ({ ids, userId }: { ids: string[]; userId: string }, { rejectWithValue }) => {
    try {
      await api.post('/notifications/mark-read', ids, { params: { user_id: userId } })
      return ids
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to mark notifications read')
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
    clearNotificationError: (state) => {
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
        action.payload.forEach((id) => {
          const item = state.items.find((n) => n.id === id)
          if (item && !item.read) {
            item.read = true
          }
        })
        state.unreadCount = state.items.filter((n) => !n.read).length
      })
  },
})

export const { setNotifications, markAsRead, clearNotificationError } = notificationSlice.actions
export default notificationSlice.reducer
