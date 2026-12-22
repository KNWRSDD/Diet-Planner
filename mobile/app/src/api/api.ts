import axios, { AxiosError, AxiosInstance } from 'axios'
import * as SecureStore from 'expo-secure-store'
import { User } from '@/types'

const API_BASE_URL = process.env.EXPO_PUBLIC_API_BASE_URL || 'http://localhost:8000'

export const api: AxiosInstance = axios.create({
  baseURL: `${API_BASE_URL}/api/v1`,
  headers: {
    'Content-Type': 'application/json',
  },
})

let isRefreshing = false
let refreshSubscribers: ((token: string) => void)[] = []

const onTokenRefreshed = (token: string) => {
  refreshSubscribers.forEach((callback) => callback(token))
  refreshSubscribers = []
}

const addRefreshSubscriber = (callback: (token: string) => void) => {
  refreshSubscribers.push(callback)
}

api.interceptors.request.use(
  async (config) => {
    const token = await SecureStore.getItemAsync('access_token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => Promise.reject(error)
)

api.interceptors.response.use(
  (response) => response,
  async (error: AxiosError) => {
    const originalRequest = error.config as any

    if (error.response?.status === 401 && !originalRequest._retry) {
      if (!isRefreshing) {
        isRefreshing = true
        originalRequest._retry = true

        try {
          const refreshToken = await SecureStore.getItemAsync('refresh_token')
          if (!refreshToken) {
            await clearAuth()
            return Promise.reject(error)
          }

          const response = await axios.post(`${API_BASE_URL}/api/v1/auth/refresh`, {
            refresh_token: refreshToken,
          })

          const { access_token } = response.data
          await SecureStore.setItemAsync('access_token', access_token)
          onTokenRefreshed(access_token)
          api.defaults.headers.common['Authorization'] = `Bearer ${access_token}`
          originalRequest.headers.Authorization = `Bearer ${access_token}`
          return api(originalRequest)
        } catch (refreshError) {
          await clearAuth()
          return Promise.reject(refreshError)
        } finally {
          isRefreshing = false
        }
      }

      return new Promise((resolve) => {
        addRefreshSubscriber((token: string) => {
          originalRequest.headers.Authorization = `Bearer ${token}`
          resolve(api(originalRequest))
        })
      })
    }

    return Promise.reject(error)
  }
)

export const setAuthTokens = async (accessToken: string, refreshToken: string) => {
  await SecureStore.setItemAsync('access_token', accessToken)
  await SecureStore.setItemAsync('refresh_token', refreshToken)
  api.defaults.headers.common['Authorization'] = `Bearer ${accessToken}`
}

export const clearAuth = async () => {
  await SecureStore.deleteItemAsync('access_token')
  await SecureStore.deleteItemAsync('refresh_token')
  delete api.defaults.headers.common['Authorization']
}

export const getStoredUser = async (): Promise<User | null> => {
  try {
    const userStr = await SecureStore.getItemAsync('user')
    return userStr ? JSON.parse(userStr) : null
  } catch {
    return null
  }
}

export const storeUser = async (user: User) => {
  await SecureStore.setItemAsync('user', JSON.stringify(user))
}
