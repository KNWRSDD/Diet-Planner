import { createSlice, createAsyncThunk, PayloadAction } from '@reduxjs/toolkit'
import { api, setAuthTokens, clearAuth, storeUser } from '@/api/api'
import { LoginFormData, RegisterFormData } from '@/utils/validation'
import { User, AuthTokens } from '@/types'

interface AuthState {
  user: User | null
  tokens: AuthTokens | null
  isAuthenticated: boolean
  isLoading: boolean
  error: string | null
}

const initialState: AuthState = {
  user: null,
  tokens: null,
  isAuthenticated: false,
  isLoading: false,
  error: null,
}

export const loginUser = createAsyncThunk(
  'auth/login',
  async (data: LoginFormData, { rejectWithValue }) => {
    try {
      const response = await api.post('/auth/login', data)
      const { access_token, refresh_token, user } = response.data
      await setAuthTokens(access_token, refresh_token)
      if (user) {
        await storeUser(user)
      }
      return { user, tokens: { access_token, refresh_token, token_type: 'bearer' } }
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Login failed')
    }
  }
)

export const registerUser = createAsyncThunk(
  'auth/register',
  async (data: RegisterFormData, { rejectWithValue }) => {
    try {
      const response = await api.post('/auth/register', data)
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Registration failed')
    }
  }
)

export const refreshAuth = createAsyncThunk(
  'auth/refresh',
  async (_, { rejectWithValue }) => {
    try {
      const response = await api.post('/auth/refresh')
      const { access_token } = response.data
      await setAuthTokens(access_token, '')
      return { access_token }
    } catch (error: any) {
      await clearAuth()
      return rejectWithValue('Session expired')
    }
  }
)

export const logoutUser = createAsyncThunk('auth/logout', async () => {
  await clearAuth()
})

const authSlice = createSlice({
  name: 'auth',
  initialState,
  reducers: {
    setCredentials: (state, action: PayloadAction<{ user: User; tokens: AuthTokens }>) => {
      state.user = action.payload.user
      state.tokens = action.payload.tokens
      state.isAuthenticated = true
      state.error = null
    },
    clearError: (state) => {
      state.error = null
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(loginUser.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(loginUser.fulfilled, (state, action) => {
        state.isLoading = false
        state.isAuthenticated = true
        state.user = action.payload.user
        state.tokens = action.payload.tokens
        state.error = null
      })
      .addCase(loginUser.rejected, (state, action) => {
        state.isLoading = false
        state.isAuthenticated = false
        state.error = action.payload as string
      })
      .addCase(registerUser.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(registerUser.fulfilled, (state) => {
        state.isLoading = false
        state.error = null
      })
      .addCase(registerUser.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload as string
      })
      .addCase(logoutUser.fulfilled, (state) => {
        state.user = null
        state.tokens = null
        state.isAuthenticated = false
        state.error = null
      })
      .addCase(refreshAuth.fulfilled, (state, action) => {
        state.isAuthenticated = true
        state.error = null
      })
      .addCase(refreshAuth.rejected, (state) => {
        state.isAuthenticated = false
        state.user = null
        state.tokens = null
      })
  },
})

export const { setCredentials, clearError } = authSlice.actions
export default authSlice.reducer
