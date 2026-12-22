import { createSlice, PayloadAction, createAsyncThunk } from '@reduxjs/toolkit'
import api from '@/api/api'
import { Recipe, RecipeCreateRequest } from '@/types'

interface RecipeState {
  recipes: Recipe[]
  currentRecipe: Recipe | null
  isLoading: boolean
  error: string | null
}

const initialState: RecipeState = {
  recipes: [],
  currentRecipe: null,
  isLoading: false,
  error: null,
}

export const fetchRecipes = createAsyncThunk(
  'recipe/fetchRecipes',
  async (_, { rejectWithValue }) => {
    try {
      const response = await api.get<APIResponse<{ items: Recipe[]; total: number }>>('/recipes')
      return response.data.data.items
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to fetch recipes')
    }
  }
)

export const createRecipe = createAsyncThunk(
  'recipe/createRecipe',
  async (data: RecipeCreateRequest & { user_id: string }, { rejectWithValue }) => {
    try {
      const response = await api.post<APIResponse<Recipe>>('/recipes', data)
      return response.data.data
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to create recipe')
    }
  }
)

export const deleteRecipe = createAsyncThunk(
  'recipe/deleteRecipe',
  async (recipeId: string, { rejectWithValue }) => {
    try {
      await api.delete(`/recipes/${recipeId}`)
      return recipeId
    } catch (error: any) {
      return rejectWithValue(error.response?.data?.message || 'Failed to delete recipe')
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
    clearRecipeError: (state) => {
      state.error = null
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(fetchRecipes.fulfilled, (state, action) => {
        state.recipes = action.payload
      })
      .addCase(createRecipe.fulfilled, (state, action) => {
        state.recipes.push(action.payload)
      })
      .addCase(deleteRecipe.fulfilled, (state, action) => {
        state.recipes = state.recipes.filter((r) => r.id !== action.payload)
      })
  },
})

export const { setCurrentRecipe, clearRecipeError } = recipeSlice.actions
export default recipeSlice.reducer
