import { useForm } from 'react-hook-form'
import { zodResolver } from '@hookform/resolvers/zod'
import { useSelector, useDispatch } from 'react-redux'
import { RootState } from '@/store/index'
import { profileUpdateSchema, ProfileUpdateFormData } from '@/utils/validation'
import { updateUserProfile } from '@/store/slices/userSlice'
import { toast } from 'react-hot-toast'
import { AlertCircle } from 'lucide-react'

export default function ProfilePage() {
  const dispatch = useDispatch()
  const { profile, isLoading } = useSelector((state: RootState) => state.user)

  const {
    register,
    handleSubmit,
    formState: { errors },
  } = useForm<ProfileUpdateFormData>({
    resolver: zodResolver(profileUpdateSchema),
    defaultValues: {
      first_name: profile?.first_name || '',
      last_name: profile?.last_name || '',
      height: profile?.height || undefined,
      weight: profile?.weight || undefined,
      age: profile?.age || undefined,
      activity_level: profile?.activity_level || undefined,
      goal_type: profile?.goal_type || undefined,
    },
  })

  const onSubmit = (data: ProfileUpdateFormData) => {
    dispatch(updateUserProfile(data) as any)
    toast.success('Profile updated successfully')
  }

  if (!profile) {
    return (
      <div className="flex h-screen items-center justify-center">
        <div className="flex items-center gap-2 text-sm text-gray-500">
          <AlertCircle className="w-4 h-4" />
          Loading profile...
        </div>
      </div>
    )
  }

  return (
    <div className="max-w-2xl mx-auto space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Profile</h1>
        <p className="text-gray-600 mt-1">Manage your account details and preferences.</p>
      </div>

      <div className="card">
        <div className="flex items-center gap-4 mb-6">
          <div className="w-16 h-16 rounded-full bg-primary-100 flex items-center justify-center text-primary-600 font-bold text-xl">
            {profile.username?.charAt(0).toUpperCase() || 'U'}
          </div>
          <div>
            <h2 className="text-lg font-semibold text-gray-900">{profile.username}</h2>
            <p className="text-sm text-gray-500">{profile.email}</p>
            <span className={`badge ${profile.role === 'admin' ? 'badge-danger' : 'badge-info'}`}>
              {profile.role}
            </span>
          </div>
        </div>

        <form onSubmit={handleSubmit(onSubmit)} className="space-y-5">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
            <div>
              <label className="label-field">First Name</label>
              <input
                {...register('first_name')}
                type="text"
                placeholder="John"
                className={`input-field ${errors.first_name ? 'border-red-500' : ''}`}
              />
              {errors.first_name && <p className="text-xs text-red-600 mt-1">{errors.first_name.message}</p>}
            </div>
            <div>
              <label className="label-field">Last Name</label>
              <input
                {...register('last_name')}
                type="text"
                placeholder="Doe"
                className={`input-field ${errors.last_name ? 'border-red-500' : ''}`}
              />
              {errors.last_name && <p className="text-xs text-red-600 mt-1">{errors.last_name.message}</p>}
            </div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-5">
            <div>
              <label className="label-field">Height (cm)</label>
              <input
                {...register('height')}
                type="number"
                placeholder="175"
                className={`input-field ${errors.height ? 'border-red-500' : ''}`}
              />
              {errors.height && <p className="text-xs text-red-600 mt-1">{errors.height.message}</p>}
            </div>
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
              <label className="label-field">Age</label>
              <input
                {...register('age')}
                type="number"
                placeholder="30"
                className={`input-field ${errors.age ? 'border-red-500' : ''}`}
              />
              {errors.age && <p className="text-xs text-red-600 mt-1">{errors.age.message}</p>}
            </div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
            <div>
              <label className="label-field">Activity Level</label>
              <select
                {...register('activity_level')}
                className="input-field"
              >
                <option value="">Select activity level</option>
                <option value="sedentary">Sedentary</option>
                <option value="light">Lightly active</option>
                <option value="moderate">Moderately active</option>
                <option value="active">Active</option>
                <option value="very_active">Very active</option>
              </select>
              {errors.activity_level && <p className="text-xs text-red-600 mt-1">{errors.activity_level.message}</p>}
            </div>
            <div>
              <label className="label-field">Goal Type</label>
              <select
                {...register('goal_type')}
                className="input-field"
              >
                <option value="">Select goal</option>
                <option value="weight_loss">Weight Loss</option>
                <option value="muscle_gain">Muscle Gain</option>
                <option value="maintenance">Maintenance</option>
                <option value="health_focus">Health Focus</option>
              </select>
              {errors.goal_type && <p className="text-xs text-red-600 mt-1">{errors.goal_type.message}</p>}
            </div>
          </div>

          <button
            type="submit"
            disabled={isLoading}
            className={`btn-primary w-full ${isLoading ? 'opacity-70' : ''}`}
          >
            {isLoading ? 'Saving...' : 'Save Changes'}
          </button>
        </form>
      </div>
    </div>
  )
}
