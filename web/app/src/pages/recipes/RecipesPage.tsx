import { useState } from 'react'
import { useSelector } from 'react-redux'
import { RootState } from '@/store/index'
import { BookOpen, Plus, Search, Loader2 } from 'lucide-react'

export default function RecipesPage() {
  const [search, setSearch] = useState('')
  const { recipes, isLoading } = useSelector((state: RootState) => state.recipe)

  const filteredRecipes = recipes.filter((r) =>
    r.name.toLowerCase().includes(search.toLowerCase())
  )

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Recipes</h1>
          <p className="text-gray-600 mt-1">Browse and save healthy recipes.</p>
        </div>
        <button className="btn-primary">
          <Plus className="w-4 h-4 mr-2" /> Add Recipe
        </button>
      </div>

      <div className="relative">
        <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400" />
        <input
          type="text"
          placeholder="Search recipes..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          className="input-field pl-10"
        />
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {filteredRecipes.length > 0 ? (
          filteredRecipes.map((recipe) => (
            <div key={recipe.id} className="card hover:shadow-md transition-shadow">
              <div className="h-32 rounded-lg bg-gray-100 mb-4 flex items-center justify-center text-gray-400">
                <BookOpen className="w-10 h-10" />
              </div>
              <h3 className="text-lg font-semibold text-gray-900">{recipe.name}</h3>
              <p className="text-sm text-gray-600 mb-3">{recipe.description || 'No description available.'}</p>
              <div className="flex items-center justify-between text-xs text-gray-500">
                <span>{recipe.servings} servings</span>
                <span>{recipe.total_time_minutes} min</span>
                <span className={`badge ${recipe.is_vegetarian ? 'badge-success' : 'badge-info'}`}>
                  {recipe.is_vegetarian ? 'Vegetarian' : 'Non-veg'}
                </span>
              </div>
              <button className="w-full btn-secondary mt-3 py-2 text-sm">View Recipe</button>
            </div>
          ))
        ) : (
          <div className="col-span-3 py-12 text-center text-gray-500">
            <BookOpen className="w-12 h-12 mx-auto mb-4 text-gray-300" />
            <h3 className="text-lg font-medium text-gray-900">No recipes found</h3>
            <p className="text-sm mt-1">Try adjusting your search or add a new recipe.</p>
          </div>
        )}
      </div>
    </div>
  )
}