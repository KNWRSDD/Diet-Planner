import { useState } from 'react'
import { useSelector } from 'react-redux'
import { RootState } from '@/store/index'
import { Plate, Plus, Loader2, Calendar } from 'lucide-react'

export default function MealsPage() {
  const [date, setDate] = useState(new Date().toISOString().split('T')[0])
  const [mealType, setMealType] = useState<'breakfast' | 'lunch' | 'dinner' | 'snack'>('breakfast')
  const { logs, isLoading } = useSelector((state: RootState) => state.meal)

  const mealTypes: { value: 'breakfast' | 'lunch' | 'dinner' | 'snack'; label: string }[] = [
    { value: 'breakfast', label: 'Breakfast' },
    { value: 'lunch', label: 'Lunch' },
    { value: 'dinner', label: 'Dinner' },
    { value: 'snack', label: 'Snack' },
  ]

  const filteredLogs = logs.filter(
    (log) => log.date === date && log.meal_type === mealType
  )

  const totalCalories = filteredLogs.reduce((sum, log) => sum + log.total_calories, 0)

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Meal Log</h1>
          <p className="text-gray-600 mt-1">Track your daily meals and nutrition intake.</p>
        </div>
        <button className="btn-primary">
          <Plus className="w-4 h-4 mr-2" /> Log Meal
        </button>
      </div>

      <div className="flex gap-4">
        <div className="relative">
          <Calendar className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400" />
          <input
            type="date"
            value={date}
            onChange={(e) => setDate(e.target.value)}
            className="input-field pl-10"
          />
        </div>
        <div className="flex gap-2">
          {mealTypes.map((mt) => (
            <button
              key={mt.value}
              onClick={() => setMealType(mt.value)}
              className={`px-4 py-2 rounded-md text-sm font-medium transition-colors ${
                mealType === mt.value
                  ? 'bg-primary-100 text-primary-700'
                  : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
              }`}
            >
              {mt.label}
            </button>
          ))}
        </div>
      </div>

      <div className="card">
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-lg font-semibold text-gray-900">
            {new Date(date).toLocaleDateString(undefined, { weekday: 'long', month: 'long', day: 'numeric' })}
          </h2>
          <div className="flex items-center gap-2">
            <Plate className="w-5 h-5 text-primary-600" />
            <span className="text-2xl font-bold text-gray-900">{totalCalories}</span>
            <span className="text-sm text-gray-500">kcal</span>
          </div>
        </div>

        <div className="table-container">
          <table className="table">
            <thead>
              <tr>
                <th>Food</th>
                <th>Quantity</th>
                <th>Calories</th>
                <th>Protein</th>
                <th>Carbs</th>
                <th>Fat</th>
                <th className="text-right">Actions</th>
              </tr>
            </thead>
            <tbody>
              {filteredLogs.length > 0 ? (
                filteredLogs.map((log) => (
                  <tr key={log.id} className="hover:bg-gray-50">
                    <td className="font-medium text-gray-900">{log.meal_type}</td>
                    <td className="text-gray-600">--</td>
                    <td className="text-gray-600">{log.total_calories}</td>
                    <td className="text-gray-600">{log.total_protein}g</td>
                    <td className="text-gray-600">{log.total_carbs}g</td>
                    <td className="text-gray-600">{log.total_fat}g</td>
                    <td className="text-right">
                      <button className="text-danger-600 hover:text-danger-700 text-sm font-medium">Remove</button>
                    </td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan="7" className="text-center py-8 text-gray-500">
                    No meals logged for {mealType} on this date.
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