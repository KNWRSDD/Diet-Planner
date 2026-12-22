import { useState } from 'react'
import { useSelector } from 'react-redux'
import { RootState } from '@/store/index'
import { ClipboardList, Plus, CheckCircle2, Loader2 } from 'lucide-react'

export default function GroceriesPage() {
  const [newItem, setNewItem] = useState('')
  const [newQuantity, setNewQuantity] = useState('')
  const { items, isLoading } = useSelector((state: RootState) => state.grocery)

  const purchasedCount = items.filter((i) => i.purchased).length

  const onAddItem = () => {
    if (!newItem || !newQuantity) return
    // toast.success(`Added ${newItem} to grocery list`)
    setNewItem('')
    setNewQuantity('')
  }

  const onTogglePurchased = (id: string) => {
    // dispatch togglePurchased(id)
  }

  return (
    <div className="max-w-3xl mx-auto space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Grocery List</h1>
          <p className="text-gray-600 mt-1">Manage your shopping list for your diet plan.</p>
        </div>
        <button className="btn-primary">
          <Plus className="w-4 h-4 mr-2" /> Add Item
        </button>
      </div>

      <div className="card">
        <div className="flex gap-3 mb-4">
          <input
            type="text"
            placeholder="Item name"
            value={newItem}
            onChange={(e) => setNewItem(e.target.value)}
            className="input-field flex-1"
          />
          <input
            type="number"
            placeholder="Qty"
            value={newQuantity}
            onChange={(e) => setNewQuantity(e.target.value)}
            className="input-field w-32"
          />
          <button
            onClick={onAddItem}
            disabled={isLoading}
            className={`btn-primary ${isLoading ? 'opacity-70' : ''}`}
          >
            {isLoading ? (
              <Loader2 className="w-4 h-4 animate-spin" />
            ) : (
              <>
                <Plus className="w-4 h-4 mr-2" /> Add
              </>
            )}
          </button>
        </div>

        <div className="flex items-center justify-between mb-4">
          <span className="text-sm font-medium text-gray-500">
            {purchasedCount} of {items.length} items purchased
          </span>
          <span className="text-sm font-semibold text-gray-900">
            {Math.round((purchasedCount / Math.max(items.length, 1)) * 100)}% complete
          </span>
        </div>

        <div className="table-container">
          <table className="table">
            <thead>
              <tr>
                <th>Item</th>
                <th>Quantity</th>
                <th>Category</th>
                <th className="text-right">Price</th>
                <th className="text-center">Status</th>
                <th className="text-right">Actions</th>
              </tr>
            </thead>
            <tbody>
              {items.length > 0 ? (
                items.map((item) => (
                  <tr key={item.id} className="hover:bg-gray-50">
                    <td className="font-medium text-gray-900">{item.name}</td>
                    <td className="text-gray-600">{item.quantity} {item.unit || ''}</td>
                    <td className="text-gray-600">{item.category || '-'}</td>
                    <td className="text-right text-gray-600">
                      {item.estimated_price ? `${item.currency} ${item.estimated_price}` : '-'}
                    </td>
                    <td className="text-center">
                      <button
                        onClick={() => onTogglePurchased(item.id)}
                        className={`p-1.5 rounded-full transition-colors ${
                          item.purchased ? 'bg-green-100 text-green-600' : 'bg-gray-100 text-gray-400 hover:bg-green-100 hover:text-green-600'
                        }`}
                      >
                        <CheckCircle2 className={`w-4 h-4 ${item.purchased ? '' : 'opacity-50'}`} />
                      </button>
                    </td>
                    <td className="text-right">
                      <button className="text-danger-600 hover:text-danger-700 text-sm font-medium">Delete</button>
                    </td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan="6" className="text-center py-8 text-gray-500">
                    <ClipboardList className="w-8 h-8 mx-auto mb-2 text-gray-300" />
                    No grocery items yet. Add items to your list.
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