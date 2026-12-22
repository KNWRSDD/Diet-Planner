import { useEffect, type ComponentType } from 'react'
import { useSelector, useDispatch } from 'react-redux'
import { RootState } from '@/store/index'
import {
  HeartPulse,
  Plate,
  Droplets,
  Scale,
  CheckCircle2,
} from 'lucide-react'
import { fetchWeightLogs } from '@/store/slices/weightSlice'

interface StatCardProps {
  title: string
  value: string | number
  subtitle?: string
  Icon: ComponentType<{ className?: string }>
  color: string
  trend?: { label: string; value: number; up: boolean }
}

function StatCard({ title, value, subtitle, Icon, color, trend }: StatCardProps) {
  return (
    <div className="card">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm font-medium text-gray-500">{title}</p>
          <p className="text-2xl font-bold text-gray-900">{value}</p>
          {subtitle && <p className="text-xs text-gray-500">{subtitle}</p>}
        </div>
        <div className={`w-10 h-10 rounded-lg ${color} flex items-center justify-center`}>
          <Icon className="w-5 h-5 text-white" />
        </div>
      </div>
      {trend && (
        <div className="mt-2 flex items-center text-xs">
          <Arrow className={`w-3 h-3 mr-1 ${trend.up ? 'text-green-600' : 'text-red-600'}`} />
          <span className={`font-medium ${trend.up ? 'text-green-600' : 'text-red-600'}`}>
            {trend.label} {Math.abs(trend.value)}%
          </span>
        </div>
      )}
    </div>
  )
}

function Arrow({ className }: { className?: string }) {
  return <svg className={className} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"><path d="M5 15l7-7 7 7"/></svg>
}

export default function DashboardPage() {
  const dispatch = useDispatch()
  const { user } = useSelector((state: RootState) => state.auth)
  const { profile } = useSelector((state: RootState) => state.user)
  const { logs: weightLogs } = useSelector((state: RootState) => state.weight)

  useEffect(() => {
    if (user?.id) {
      dispatch(fetchWeightLogs(user.id))
    }
  }, [dispatch, user?.id])

  const latestWeight = weightLogs[weightLogs.length - 1]

  const updatedStats = [
    { title: 'Daily Calories', value: '--', subtitle: 'Target: 2000 kcal', Icon: HeartPulse, color: 'bg-red-100 text-red-600' },
    { title: 'Water Intake', value: '--', subtitle: 'Goal: 2.5L', Icon: Droplets, color: 'bg-blue-100 text-blue-600' },
    { title: 'Weight', value: latestWeight ? `${latestWeight.weight} kg` : (profile?.weight ? `${profile.weight} kg` : '--'), subtitle: 'Latest measurement', Icon: Scale, color: 'bg-green-100 text-green-600' },
    { title: 'Meals Logged', value: '--', subtitle: 'Today', Icon: Plate, color: 'bg-orange-100 text-orange-600' },
  ]

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Dashboard</h1>
        <p className="text-gray-600 mt-1">
          Welcome back, {user?.username}! Here's your progress overview.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        {updatedStats.map((stat, i) => (
          <StatCard key={i} {...stat} />
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="card">
          <div className="flex items-center justify-between mb-4">
            <h2 className="text-lg font-semibold text-gray-900">Recent Weight</h2>
            <a href="/weight" className="text-sm text-primary-600 hover:text-primary-700 font-medium">
              View all
            </a>
          </div>
          <div className="space-y-3">
            {weightLogs.length > 0 ? (
              weightLogs.slice(0, 5).map((log) => (
                <div key={log.id} className="flex items-center justify-between p-3 rounded-lg border border-gray-100 bg-gray-50">
                  <div>
                    <p className="text-sm font-medium text-gray-900">{new Date(log.date).toLocaleDateString()}</p>
                    <p className="text-xs text-gray-500">{log.notes || 'No notes'}</p>
                  </div>
                  <span className="font-semibold text-gray-900">{log.weight} kg</span>
                </div>
              ))
            ) : (
              <div className="text-center py-8 text-gray-500 text-sm">
                <CheckCircle2 className="mx-auto mb-2 w-6 h-6 text-gray-300" />
                No weight logs yet. Start tracking your progress.
              </div>
            )}
          </div>
        </div>

        <div className="card">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">Quick Actions</h2>
          <div className="grid grid-cols-2 gap-3">
            <button className="btn-primary py-3 text-sm">Log Meal</button>
            <button className="btn-secondary py-3 text-sm">Log Water</button>
            <button className="btn-primary py-3 text-sm">Log Weight</button>
            <button className="btn-secondary py-3 text-sm">View Diet Plan</button>
          </div>
        </div>
      </div>
    </div>
  )
}