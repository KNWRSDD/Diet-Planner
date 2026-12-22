import { createSlice, createAsyncThunk, PayloadAction } from '@reduxjs/toolkit'
import { api } from '@/api/api'
import { Recipe } from '@/types'

interface RecipeState {
  items: Recipe[]
  currentRecipe: Recipe | null
  isLoading: boolean
  error: string | null
}

const initialState: RecipeState = {
  items: [],
  currentRecipe: null,
  isLoading: false,
  error: null,
}

export const fetchRecipes = createAsyncThunk(
  'recipes/fetch',
  async (_, { rejectWithValue }) => {
    try {
      const response = await api.get('/recipes')
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to fetch recipes')
    }
  }
)

export const createRecipe = createAsyncThunk(
  'recipes/create',
  async (data: any, { rejectWithValue }) => {
    try {
      const response = await api.post('/recipes', data)
      return response.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to create recipe')
    }
  }
)

export const deleteRecipe = createAsyncThunk(
  'recipes/delete',
  async (id: string, { rejectWithValue }) => {
    try {
      await api.delete(`/recipes/${id}`)
      return id
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.detail || 'Failed to delete recipe')
    }
  }
)

const recipeSlice = createSlice({
  name: 'recipe',
  initialState,
  reducers: {
    setCurrentRecipe: (state, action: PayloadAction<Recipe | null>) => {
      state.currentRecipe = action.payload
    },
    clearError: (state) => {
      state.error = null
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(fetchRecipes.fulfilled, (state, action) => {
        state.items = action.payload
      })
      .addCase(createRecipe.fulfilled, (state, action) => {
        state.items.push(action.payload)
      })
      .addCase(deleteRecipe.fulfilled, (state, action) => {
        state.items = state.items.filter((r) => r.id !== action.payload)
      })
  },
})

export const { setCurrentRecipe, clearError } = recipeSlice.actions
export default recipeSlice.reducer
