import { useForm } from 'react-hook-form'
import { zodResolver } from '@hookform/resolvers/zod'
import { useSelector, useDispatch } from 'react-redux'
import { RootState } from '@/store/index'
import { nutritionCalculationSchema, NutritionCalculationFormData } from '@/utils/validation'
import { calculateNutrition } from '@/store/slices/nutritionSlice'
import { Calculator, Loader2 } from 'lucide-react'

export default function NutritionPage() {
  const dispatch = useDispatch()
  const { calculation, isLoading, error } = useSelector((state: RootState) => state.nutrition)

  const {
    register,
    handleSubmit,
    formState: { errors },
  } = useForm<NutritionCalculationFormData>({
    resolver: zodResolver(nutritionCalculationSchema),
  })

  const onSubmit = (data: NutritionCalculationFormData) => {
    dispatch(calculateNutrition(data) as any)
  }

  return (
    <div className="max-w-2xl mx-auto space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Nutrition Calculator</h1>
        <p className="text-gray-600 mt-1">
          Calculate your daily calorie and macronutrient needs based on your profile.
        </p>
      </div>

      {error && (
        <div className="p-3 rounded-md bg-red-50 border border-red-200 text-red-800 text-sm">
          {error}
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="card">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">Your Details</h2>
          <form onSubmit={handleSubmit(onSubmit)} className="space-y-4">
            <div>
              <label className="label-field">Weight (kg)</label>
              <input
                {...register('weight')}
                type="number"
                step="0.1"
                placeholder="70"
                className={`input-field ${errors.weight ? 'border-red-500' : ''}`}
              />
              {errors.weight && <p className="text-xs text-red-600 mt-1">{errors.weight.message}</p>}
            </div>
            <div>
              <label className="label-field">Height (cm)</label>
              <input
                {...register('height')}
                type="number"
                step="0.1"
                placeholder="175"
                className={`input-field ${errors.height ? 'border-red-500' : ''}`}
              />
              {errors.height && <p className="text-xs text-red-600 mt-1">{errors.height.message}</p>}
            </div>
            <div>
              <label className="label-field">Age</label>
              <input
                {...register('age')}
                type="number"
                placeholder="30"
                className={`input-field ${errors.age ? 'border-red-500' : ''}`}
              />
              {errors.age && <p className="text-xs text-red-600 mt-1">{errors.age.message}</p>}
            </div>
            <div>
              <label className="label-field">Gender</label>
              <select {...register('gender')} className="input-field">
                <option value="male">Male</option>
                <option value="female">Female</option>
                <option value="other">Other</option>
              </select>
            </div>
            <div>
              <label className="label-field">Activity Level</label>
              <select {...register('activity_level')} className="input-field">
                <option value="sedentary">Sedentary (little or no exercise)</option>
                <option value="light">Lightly active (light exercise 1-3 days/week)</option>
                <option value="moderate">Moderately active (moderate exercise 3-5 days/week)</option>
                <option value="active">Active (hard exercise 6-7 days/week)</option>
                <option value="very_active">Very active (very hard exercise & physical job)</option>
              </select>
            </div>
            <div>
              <label className="label-field">Goal Type</label>
              <select {...register('goal_type')} className="input-field">
                <option value="weight_loss">Weight Loss</option>
                <option value="muscle_gain">Muscle Gain</option>
                <option value="maintenance">Maintenance</option>
                <option value="health_focus">Health Focus</option>
              </select>
            </div>
            <button
              type="submit"
              disabled={isLoading}
              className={`btn-primary w-full ${isLoading ? 'opacity-70' : ''}`}
            >
              {isLoading ? (
                <>
                  <Loader2 className="w-4 h-4 animate-spin mr-2" />
                  Calculating...
                </>
              ) : (
                <Calculator className="w-4 h-4 mr-2" />Calculate Nutrition
              )}
            </button>
          </form>
        </div>

        {calculation && (
          <div className="card">
            <h2 className="text-lg font-semibold text-gray-900 mb-4">Results</h2>
            <div className="grid grid-cols-2 gap-4">
              <div className="p-4 rounded-lg bg-gray-50 border border-gray-200">
                <p className="text-xs font-medium text-gray-500 uppercase tracking-wider">Daily Calories</p>
                <p className="text-2xl font-bold text-gray-900">{calculation.calories} kcal</p>
              </div>
              <div className="p-4 rounded-lg bg-gray-50 border border-gray-200">
                <p className="text-xs font-medium text-gray-500 uppercase tracking-wider">Protein</p>
                <p className="text-2xl font-bold text-gray-900">{calculation.protein}g</p>
              </div>
              <div className="p-4 rounded-lg bg-gray-50 border border-gray-200">
                <p className="text-xs font-medium text-gray-500 uppercase tracking-wider">Carbs</p>
                <p className="text-2xl font-bold text-gray-900">{calculation.carbs}g</p>
              </div>
              <div className="p-4 rounded-lg bg-gray-50 border border-gray-200">
                <p className="text-xs font-medium text-gray-500 uppercase tracking-wider">Fat</p>
                <p className="text-2xl font-bold text-gray-900">{calculation.fat}g</p>
              </div>
              <div className="p-4 rounded-lg bg-gray-50 border border-gray-200">
                <p className="text-xs font-medium text-gray-500 uppercase tracking-wider">Fiber</p>
                <p className="text-2xl font-bold text-gray-900">{calculation.fiber}g</p>
              </div>
              {calculation.bmr && (
                <div className="p-4 rounded-lg bg-gray-50 border border-gray-200">
                  <p className="text-xs font-medium text-gray-500 uppercase tracking-wider">BMR</p>
                  <p className="text-2xl font-bold text-gray-900">{calculation.bmr} kcal</p>
                </div>
              )}
              {calculation.tdee && (
                <div className="p-4 rounded-lg bg-gray-50 border border-gray-200">
                  <p className="text-xs font-medium text-gray-500 uppercase tracking-wider">TDEE</p>
                  <p className="text-2xl font-bold text-gray-900">{calculation.tdee} kcal</p>
                </div>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
