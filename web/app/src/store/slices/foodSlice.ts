import { createSlice, PayloadAction, createAsyncThunk } from '@reduxjs/toolkit'
import api from '@/api/api'
import { FoodItem, APIResponse, PaginatedResponse } from '@/types'

interface FoodState {
  items: FoodItem[]
  isLoading: boolean
  error: string | null
  filters: {
    search: string
    cuisine: string
    vegetarian: boolean
    vegan: boolean
  }
}

const initialState: FoodState = {
  items: [],
  isLoading: false,
  error: null,
  filters: {
    search: '',
    cuisine: '',
    vegetarian: false,
    vegan: false,
  },
}

export const fetchFoods = createAsyncThunk(
  'food/fetchAll',
  async ({ search, cuisine, vegetarian, vegan }: Partial<FoodState['filters']>, { rejectWithValue }) => {
    try {
      const params: Record<string, string | boolean | number> = {}
      if (search) params.search = search
      if (cuisine) params.cuisine = cuisine
      if (vegetarian) params.vegetarian = vegetarian
      if (vegan) params.vegan = vegan

      const response = await api.get<APIResponse<PaginatedResponse<FoodItem>>>('/foods', { params })
      return response.data.data.items
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to fetch foods')
    }
  }
)

export const searchFoods = createAsyncThunk(
  'food/search',
  async (search: string, { rejectWithValue }) => {
    try {
      const response = await api.get<APIResponse<PaginatedResponse<FoodItem>>>('/foods/search', {
        params: { search },
      })
      return response.data.data.items
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to search foods')
    }
  }
)

const foodSlice = createSlice({
  name: 'food',
  initialState,
  reducers: {
    setFilters: (state, action: PayloadAction<Partial<FoodState['filters']>>) => {
      state.filters = { ...state.filters, ...action.payload }
    },
    clearError: (state) => {
      state.error = null
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(fetchFoods.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(fetchFoods.fulfilled, (state, action) => {
        state.isLoading = false
        state.items = action.payload
      })
      .addCase(fetchFoods.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload as string
      })
      .addCase(searchFoods.pending, (state) => {
        state.isLoading = true
        state.error = null
      })
      .addCase(searchFoods.fulfilled, (state, action) => {
        state.isLoading = false
        state.items = action.payload
      })
      .addCase(searchFoods.rejected, (state, action) => {
        state.isLoading = false
        state.error = action.payload as string
      })
  },
})

export const { setFilters, clearError } = foodSlice.actions
export default foodSlice.reducer