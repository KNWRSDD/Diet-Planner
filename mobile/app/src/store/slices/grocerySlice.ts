import { createSlice, createAsyncThunk, PayloadAction } from '@reduxjs/toolkit'
import { api } from '@/api/api'
import { GroceryItem } from '@/types'

interface GroceryState {
  items: GroceryItem[]
  isLoading: boolean
  error: string | null
}

const initialState: GroceryState = {
  items: [],
  isLoading: false,
  error: null,
}

export const fetchGroceryItems = createAsyncThunk(
  'grocery/fetchItems',
  async (_, { rejectWithValue }) => {
    try {
      const response = await api.get('/groceries')
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch grocery items')
    }
  }
)

export const createGroceryItem = createAsyncThunk(
  'grocery/createItem',
  async (data: any, { rejectWithValue }) => {
    try {
      const response = await api.post('/groceries', data)
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to create grocery item')
    }
  }
)

export const updateGroceryItem = createAsyncThunk(
  'grocery/updateItem',
  async (data: { id: string; purchased: boolean }, { rejectWithValue }) => {
    try {
      const response = await api.put(`/groceries/${data.id}`, { purchased: data.purchased })
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to update grocery item')
    }
  }
)

const grocerySlice = createSlice({
  name: 'grocery',
  initialState,
  reducers: {
    setGroceryItems: (state, action: PayloadAction<GroceryItem[]>) => {
      state.items = action.payload
    },
    togglePurchased: (state, action: PayloadAction<string>) => {
      const item = state.items.find((i) => i.id === action.payload)
      if (item) {
        item.purchased = !item.purchased
      }
    },
    clearError: (state) => {
      state.error = null
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(fetchGroceryItems.fulfilled, (state, action) => {
        state.items = action.payload
      })
      .addCase(createGroceryItem.fulfilled, (state, action) => {
        state.items.push(action.payload)
      })
      .addCase(updateGroceryItem.fulfilled, (state, action) => {
        const item = state.items.find((i) => i.id === action.payload.id)
        if (item) {
          item.purchased = action.payload.purchased
        }
      })
  },
})

export const { setGroceryItems, togglePurchased, clearError } = grocerySlice.actions
export default grocerySlice.reducer
