import { createSlice, PayloadAction, createAsyncThunk } from '@reduxjs/toolkit'
import api from '@/api/api'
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
  async ({ dietPlanId, userId }: { dietPlanId: string; userId: string }, { rejectWithValue }) => {
    try {
      const response = await api.get<APIResponse<{ items: GroceryItem[] }>>(`/groceries/plan/${dietPlanId}`, {
        params: { user_id: userId },
      })
      return response.data.data.items
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to fetch grocery items')
    }
  }
)

export const createGroceryItem = createAsyncThunk(
  'grocery/createItem',
  async (data: { diet_plan_id: string; user_id: string; name: string; quantity: number; unit?: string; estimated_price?: number; store?: string; category?: string; notes?: string }, { rejectWithValue }) => {
    try {
      const response = await api.post<APIResponse<GroceryItem>>('/groceries', data)
      return response.data.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to create grocery item')
    }
  }
)

export const updateGroceryItem = createAsyncThunk(
  'grocery/updateItem',
  async ({ itemId, updates }: { itemId: string; updates: Partial<GroceryItem> }, { rejectWithValue }) => {
    try {
      await api.put('/groceries/update', { item_ids: [itemId], updates })
      return { itemId, updates }
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to update grocery item')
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
    clearGroceryError: (state) => {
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
  },
})

export const { setGroceryItems, togglePurchased, clearGroceryError } = grocerySlice.actions
export default grocerySlice.reducer
