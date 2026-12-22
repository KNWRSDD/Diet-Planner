import { useState } from 'react'
import { useSelector } from 'react-redux'
import { RootState } from '@/store/index'
import { Droplets, Loader2 } from 'lucide-react'

export default function WaterPage() {
  const [amount, setAmount] = useState('')
  const { today, logs, isLoading } = useSelector((state: RootState) => state.water)

  const dailyGoal = 2500 // ml
  const currentIntake = today?.total_ml || 0
  const progress = Math.min((currentIntake / dailyGoal) * 100, 100)

  const onLogWater = () => {
    const amt = parseFloat(amount)
    if (!amt || amt <= 0) return
    // toast.success(`Logged ${amt}ml of water`)
    setAmount('')
  }

  return (
    <div className="max-w-2xl mx-auto space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Water Intake</h1>
        <p className="text-gray-600 mt-1">Track your daily hydration and stay on top of your water goals.</p>
      </div>

      <div className="card">
        <div className="flex items-center justify-between mb-6">
          <div>
            <h2 className="text-lg font-semibold text-gray-900">Today's Progress</h2>
            <p className="text-gray-500 text-sm">{new Date().toLocaleDateString()}</p>
          </div>
          <span className="text-3xl font-bold text-gray-900">{progress.toFixed(0)}%</span>
        </div>

        <div className="w-full bg-gray-200 rounded-full h-4 mb-6">
          <div
            className={`bg-primary-600 h-4 rounded-full transition-all duration-500`}
            style={{ width: `${progress}%` }}
          />
        </div>

        <div className="grid grid-cols-3 gap-4 text-center">
          <div>
            <p className="text-xs font-medium text-gray-500 uppercase tracking-wider">Goal</p>
            <p className="text-lg font-bold text-gray-900">{dailyGoal}ml</p>
          </div>
          <div>
            <p className="text-xs font-medium text-gray-500 uppercase tracking-wider">Consumed</p>
            <p className="text-lg font-bold text-gray-900">{currentIntake}ml</p>
          </div>
          <div>
            <p className="text-xs font-medium text-gray-500 uppercase tracking-wider">Remaining</p>
            <p className="text-lg font-bold text-gray-900">{Math.max(0, dailyGoal - currentIntake)}ml</p>
          </div>
        </div>

        <div className="flex gap-3">
          <input
            type="number"
            placeholder="Amount (ml)"
            value={amount}
            onChange={(e) => setAmount(e.target.value)}
            className="input-field flex-1"
          />
          <button
            onClick={onLogWater}
            disabled={isLoading}
            className={`btn-primary ${isLoading ? 'opacity-70' : ''}`}
          >
            {isLoading ? (
              <Loader2 className="w-4 h-4 animate-spin" />
            ) : (
              <>
                <Droplets className="w-4 h-4 mr-2" /> Log
              </>
            )}
          </button>
        </div>
      </div>

      <div className="card">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">Recent History</h2>
        <div className="table-container">
          <table className="table">
            <thead>
              <tr>
                <th>Date</th>
                <th>Amount</th>
                <th>Goal</th>
                <th className="text-right">Status</th>
              </tr>
            </thead>
            <tbody>
              {logs.length > 0 ? (
                logs.slice(0, 7).map((log) => (
                  <tr key={log.id} className="hover:bg-gray-50">
                    <td className="font-medium text-gray-900">{new Date(log.date).toLocaleDateString()}</td>
                    <td className="text-gray-600">{log.total_ml}ml</td>
                    <td className="text-gray-600">{log.goal_ml}ml</td>
                    <td className="text-right">
                      <span className={`badge ${log.total_ml >= log.goal_ml ? 'badge-success' : 'badge-warning'}`}>
                        {log.total_ml >= log.goal_ml ? 'Goal Met' : 'In Progress'}
                      </span>
                    </td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan="4" className="text-center py-8 text-gray-500">
                    No water logs yet.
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