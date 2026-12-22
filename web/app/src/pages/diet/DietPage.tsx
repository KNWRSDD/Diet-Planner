import { useState } from 'react'
import { useSelector } from 'react-redux'
import { RootState } from '@/store/index'
import { ClipboardList, Plus, Loader2 } from 'lucide-react'

export default function DietPage() {
  const [view, setView] = useState<'plans' | 'generate'>('plans')
  const { plans, isLoading } = useSelector((state: RootState) => state.diet)

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Diet Plans</h1>
          <p className="text-gray-600 mt-1">Manage your personalized nutrition plans.</p>
        </div>
        <div className="flex gap-2">
          <button
            onClick={() => setView('plans')}
            className={`px-4 py-2 rounded-md text-sm font-medium transition-colors ${
              view === 'plans'
                ? 'bg-primary-100 text-primary-700'
                : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
            }`}
          >
            My Plans
          </button>
          <button
            onClick={() => setView('generate')}
            className={`px-4 py-2 rounded-md text-sm font-medium transition-colors ${
              view === 'generate'
                ? 'bg-primary-100 text-primary-700'
                : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
            }`}
          >
            Generate Plan
          </button>
        </div>
      </div>

      {view === 'plans' && (
        <div className="space-y-4">
          {plans.length > 0 ? (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {plans.map((plan) => (
                <div key={plan.id} className="card p-5">
                  <div className="flex items-center justify-between mb-4">
                    <h3 className="text-lg font-semibold text-gray-900">{plan.plan_name}</h3>
                    <span className={`badge ${plan.is_active ? 'badge-success' : 'badge-info'}`}>
                      {plan.is_active ? 'Active' : 'Inactive'}
                    </span>
                  </div>
                  <div className="mb-4">
                    <p className="text-sm font-medium text-gray-500 uppercase tracking-wider">Total Calories</p>
                    <p className="text-2xl font-bold text-gray-900">{plan.total_calories} kcal</p>
                  </div>
                  <div className="flex gap-2">
                    <button className="btn-primary w-full py-2 text-sm">View Details</button>
                    <button className="btn-secondary w-full py-2 text-sm">Edit</button>
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <div className="card p-12 text-center">
              <ClipboardList className="w-12 h-12 mx-auto mb-4 text-gray-300" />
              <h3 className="text-lg font-medium text-gray-900">No diet plans yet</h3>
              <p className="text-gray-500 mt-1">Generate your first personalized diet plan.</p>
              <button
                onClick={() => setView('generate')}
                className="btn-primary mt-4"
              >
                <Plus className="w-4 h-4 mr-2" /> Generate Plan
              </button>
            </div>
          )}
        </div>
      )}

      {view === 'generate' && (
        <div className="card">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">Generate New Diet Plan</h2>
          <p className="text-sm text-gray-600 mb-6">
            Create a personalized diet plan based on your nutrition goals and preferences.
          </p>
          <div className="space-y-4">
            <div>
              <label className="label-field">Goal Type</label>
              <select className="input-field">
                <option value="weight_loss">Weight Loss</option>
                <option value="muscle_gain">Muscle Gain</option>
                <option value="maintenance">Maintenance</option>
                <option value="health_focus">Health Focus</option>
              </select>
            </div>
            <div>
              <label className="label-field">Preferred Cuisines</label>
              <div className="flex gap-2">
                <label className="flex items-center gap-2">
                  <input type="checkbox" className="rounded text-primary-600 focus:ring-primary-500" /> Indian
                </label>
                <label className="flex items-center gap-2">
                  <input type="checkbox" className="rounded text-primary-600 focus:ring-primary-500" /> Continental
                </label>
                <label className="flex items-center gap-2">
                  <input type="checkbox" className="rounded text-primary-600 focus:ring-primary-500" /> Mediterranean
                </label>
              </div>
            </div>
            <div>
              <label className="label-field">Meal Frequency</label>
              <select className="input-field">
                <option value="3">3 meals per day</option>
                <option value="4">4 meals per day</option>
                <option value="5">5 meals per day</option>
              </select>
            </div>
            <div>
              <label className="label-field">Allergies</label>
              <input type="text" placeholder="e.g. nuts, dairy, gluten" className="input-field" />
            </div>
            <div>
              <label className="label-field">Dietary Restrictions</label>
              <input type="text" placeholder="e.g. vegetarian, vegan, keto" className="input-field" />
            </div>
            <button className="btn-primary w-full py-3" disabled={isLoading}>
              {isLoading ? (
                <Loader2 className="w-4 h-4 animate-spin" />
              ) : (
                'Generate Diet Plan'
              )}
            </button>
          </div>
        </div>
      )}
    </div>
  )
}