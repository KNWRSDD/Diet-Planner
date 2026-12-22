import { useState, useEffect } from 'react'
import { useSelector } from 'react-redux'
import { FoodItem } from '@/types'
import { Search, Filter, Plus } from 'lucide-react'

import { RootState } from '@/store'

export default function FoodPage() {
  const [search, setSearch] = useState('')

  const foods: FoodItem[] = useSelector((state: RootState) => state.food.items)
  const isLoading = useSelector((state: RootState) => state.food.isLoading)

  useEffect(() => {
    // Foods would be fetched from API - placeholder for now
  }, [])

  const filteredFoods = foods.filter((f) =>
    f.name.toLowerCase().includes(search.toLowerCase())
  )

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Food Database</h1>
          <p className="text-gray-600 mt-1">Search and explore foods with nutrition information.</p>
        </div>
        <button className="btn-primary">
          <Plus className="w-4 h-4 mr-2" /> Add Food
        </button>
      </div>

      <div className="flex gap-2">
        <div className="relative flex-1">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400" />
          <input
            type="text"
            placeholder="Search foods..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="input-field pl-10"
          />
        </div>
        <button className="btn-secondary">
          <Filter className="w-4 h-4 mr-2" /> Filter
        </button>
      </div>

      <div className="card">
        <div className="table-container">
          <table className="table">
            <thead>
              <tr>
                <th>Name</th>
                <th>Serving Size</th>
                <th>Calories</th>
                <th>Protein</th>
                <th>Carbs</th>
                <th>Fat</th>
                <th>Cuisine</th>
                <th className="text-right">Actions</th>
              </tr>
            </thead>
            <tbody>
              {filteredFoods.length > 0 ? (
                filteredFoods.map((food) => (
                  <tr key={food.id} className="hover:bg-gray-50">
                    <td className="font-medium text-gray-900">{food.name}</td>
                    <td className="text-gray-600">{food.serving_size}g</td>
                    <td className="text-gray-600">{food.calories} kcal</td>
                    <td className="text-gray-600">{food.protein}g</td>
                    <td className="text-gray-600">{food.carbs}g</td>
                    <td className="text-gray-600">{food.fat}g</td>
                    <td>
                      <span className="badge badge-info">{food.cuisine_type || 'Other'}</span>
                    </td>
                    <td className="text-right">
                      <button className="text-primary-600 hover:text-primary-700 text-sm font-medium">Log</button>
                    </td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan="8" className="text-center py-8 text-gray-500">
                    No foods found matching your search.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  )
}