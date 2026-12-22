import { useState } from 'react'
import { useSelector } from 'react-redux'
import { RootState } from '@/store/index'
import { Bell, Loader2 } from 'lucide-react'

export default function NotificationsPage() {
  const [view, setView] = useState<'all' | 'unread'>('all')
  const { items, unreadCount, isLoading } = useSelector((state: RootState) => state.notification)

  const filteredItems = view === 'unread' ? items.filter((n) => !n.read) : items

  const onMarkAllRead = () => {
    // dispatch markNotificationsRead...
  }

  return (
    <div className="max-w-3xl mx-auto space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Notifications</h1>
          <p className="text-gray-600 mt-1">Stay updated with your diet and health notifications.</p>
        </div>
        {unreadCount > 0 && (
          <button onClick={onMarkAllRead} className="text-sm text-primary-600 hover:text-primary-700 font-medium">
            Mark all as read ({unreadCount})
          </button>
        )}
      </div>

      <div className="flex gap-2">
        <button
          onClick={() => setView('all')}
          className={`px-4 py-2 rounded-md text-sm font-medium transition-colors ${
            view === 'all'
              ? 'bg-primary-100 text-primary-700'
              : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
          }`}
        >
          All ({items.length})
        </button>
        <button
          onClick={() => setView('unread')}
          className={`px-4 py-2 rounded-md text-sm font-medium transition-colors ${
            view === 'unread'
              ? 'bg-primary-100 text-primary-700'
              : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
          }`}
        >
          Unread ({unreadCount})
        </button>
      </div>

      <div className="card">
        <div className="table-container">
          <table className="table">
            <thead>
              <tr>
                <th>Title</th>
                <th>Message</th>
                <th>Type</th>
                <th>Date</th>
                <th className="text-right">Status</th>
              </tr>
            </thead>
            <tbody>
              {filteredItems.length > 0 ? (
                filteredItems.map((notification) => (
                  <tr key={notification.id} className={`hover:bg-gray-50 ${!notification.read ? 'bg-blue-50' : ''}`}>
                    <td className="font-medium text-gray-900">{notification.title}</td>
                    <td className="text-gray-600">{notification.message}</td>
                    <td>
                      <span className="badge badge-info">{notification.notification_type}</span>
                    </td>
                    <td className="text-gray-600">{new Date(notification.created_at || new Date().toISOString()).toLocaleDateString()}</td>
                    <td className="text-right">
                      <span className={`badge ${notification.read ? 'badge-success' : 'badge-warning'}`}>
                        {notification.read ? 'Read' : 'Unread'}
                      </span>
                    </td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan="5" className="text-center py-8 text-gray-500">
                    <Bell className="w-8 h-8 mx-auto mb-2 text-gray-300" />
                    {view === 'unread' ? (
                      <p className="text-sm font-medium text-gray-900">No unread notifications</p>
                    ) : (
                      <p className="text-sm font-medium text-gray-900">No notifications yet</p>
                    )}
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