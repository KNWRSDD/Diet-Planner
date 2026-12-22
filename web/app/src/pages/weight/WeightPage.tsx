import { useState } from 'react'
import { useSelector } from 'react-redux'
import { RootState } from '@/store/index'
import { Scale, Loader2, TrendingUp } from 'lucide-react'

export default function WeightPage() {
  const [weight, setWeight] = useState('')
  const [notes, setNotes] = useState('')
  const { logs, today, isLoading } = useSelector((state: RootState) => state.weight)

  const onAddWeight = () => {
    const w = parseFloat(weight)
    if (!w || w <= 0) return
    // toast.success(`Logged ${w} kg`)
    setWeight('')
    setNotes('')
  }

  return (
    <div className="max-w-2xl mx-auto space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Weight Tracker</h1>
        <p className="text-gray-600 mt-1">Monitor your weight progress over time.</p>
      </div>

      <div className="card">
        <div className="flex items-center justify-between mb-6">
          <div>
            <h2 className="text-lg font-semibold text-gray-900">Log Weight</h2>
            <p className="text-gray-500 text-sm">{new Date().toLocaleDateString()}</p>
          </div>
          {today && (
            <span className="text-lg font-bold text-gray-900">{today.weight} kg</span>
          )}
        </div>

        <form onSubmit={(e) => { e.preventDefault(); onAddWeight() }} className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div>
            <label className="label-field">Weight (kg)</label>
            <input
              type="number"
              step="0.1"
              value={weight}
              onChange={(e) => setWeight(e.target.value)}
              placeholder="70.5"
              className="input-field"
            />
          </div>
          <div className="md:col-span-2">
            <label className="label-field">Notes</label>
            <input
              type="text"
              value={notes}
              onChange={(e) => setNotes(e.target.value)}
              placeholder="How you feel, milestones, etc."
              className="input-field"
            />
          </div>
          <button
            type="submit"
            disabled={isLoading}
            className={`btn-primary ${isLoading ? 'opacity-70' : ''}`}
          >
            {isLoading ? (
              <Loader2 className="w-4 h-4 animate-spin" />
            ) : (
              <>
                <Scale className="w-4 h-4 mr-2" /> Log Weight
              </>
            )}
          </button>
        </form>
      </div>

      <div className="card">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">Weight History</h2>
        <div className="table-container">
          <table className="table">
            <thead>
              <tr>
                <th>Date</th>
                <th>Weight</th>
                <th>Notes</th>
                <th className="text-right">Actions</th>
              </tr>
            </thead>
            <tbody>
              {logs.length > 0 ? (
                logs.map((log) => (
                  <tr key={log.id} className="hover:bg-gray-50">
                    <td className="font-medium text-gray-900">{new Date(log.date).toLocaleDateString()}</td>
                    <td className="text-gray-600">{log.weight} kg</td>
                    <td className="text-gray-600">{log.notes || '-'}</td>
                    <td className="text-right">
                      <button className="text-danger-600 hover:text-danger-700 text-sm font-medium">Delete</button>
                    </td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan="4" className="text-center py-8 text-gray-500">
                    <TrendingUp className="mx-auto mb-2 w-8 h-8 text-gray-300" />
                    No weight logs yet. Start tracking your progress.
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