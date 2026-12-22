import { useState } from 'react'
import { useSelector } from 'react-redux'
import { RootState } from '@/store/index'
import { ShieldCheck, Users, Activity } from 'lucide-react'

export default function AdminPage() {
  const [tab, setTab] = useState<'users' | 'stats'>('users')
  const { user } = useSelector((state: RootState) => state.auth)

  if (user?.role !== 'admin') {
    return (
      <div className="flex h-screen flex-col items-center justify-center text-center">
        <ShieldCheck className="w-16 h-16 mb-4 text-gray-400" />
        <h1 className="text-2xl font-bold text-gray-900">Access Denied</h1>
        <p className="text-gray-600 mt-1">You don't have permission to view the admin panel.</p>
      </div>
    )
  }

  return (
    <div className="max-w-6xl mx-auto space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Admin Panel</h1>
        <p className="text-gray-600 mt-1">Manage users, view system statistics, and configure the platform.</p>
      </div>

      <div className="flex gap-2">
        <button
          onClick={() => setTab('users')}
          className={`px-4 py-2 rounded-md text-sm font-medium transition-colors ${
            tab === 'users'
              ? 'bg-primary-100 text-primary-700'
              : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
          }`}
        >
          <Users className="w-4 h-4 mr-2" /> Users
        </button>
        <button
          onClick={() => setTab('stats')}
          className={`px-4 py-2 rounded-md text-sm font-medium transition-colors ${
            tab === 'stats'
              ? 'bg-primary-100 text-primary-700'
              : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
          }`}
        >
          <Activity className="w-4 h-4 mr-2" /> Statistics
        </button>
      </div>

      {tab === 'users' && (
        <div className="card">
          <div className="table-container">
            <table className="table">
              <thead>
                <tr>
                  <th>Name</th>
                  <th>Email</th>
                  <th>Role</th>
                  <th>Status</th>
                  <th>Joined</th>
                  <th className="text-right">Actions</th>
                </tr>
              </thead>
              <tbody>
                <tr className="hover:bg-gray-50">
                  <td className="font-medium text-gray-900">Admin User</td>
                  <td className="text-gray-600">admin@dietplanner.com</td>
                  <td>
                    <span className="badge badge-danger">Admin</span>
                  </td>
                  <td>
                    <span className="badge badge-success">Active</span>
                  </td>
                  <td className="text-gray-600">2024-01-01</td>
                  <td className="text-right">
                    <button className="text-primary-600 hover:text-primary-700 text-sm font-medium">Edit</button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      )}

      {tab === 'stats' && (
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="card">
            <p className="text-sm font-medium text-gray-500 uppercase tracking-wider">Total Users</p>
            <p className="text-2xl font-bold text-gray-900">1,234</p>
            <p className="text-xs text-green-600 mt-1">↑ 12% this month</p>
          </div>
          <div className="card">
            <p className="text-sm font-medium text-gray-500 uppercase tracking-wider">Active Plans</p>
            <p className="text-2xl font-bold text-gray-900">856</p>
            <p className="text-xs text-green-600 mt-1">↑ 8% this month</p>
          </div>
          <div className="card">
            <p className="text-sm font-medium text-gray-500 uppercase tracking-wider">Meals Logged</p>
            <p className="text-2xl font-bold text-gray-900">45,210</p>
            <p className="text-xs text-green-600 mt-1">↑ 15% this month</p>
          </div>
        </div>
      )}
    </div>
  )
}
