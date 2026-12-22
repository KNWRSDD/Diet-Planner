import { Link, useLocation, useNavigate } from 'react-router-dom'
import { useDispatch, useSelector } from 'react-redux'
import { RootState } from '@/store/index'
import { ReactNode } from 'react'
import { LogOut, Menu, User, ShieldCheck, HeartPulse, Plate, Bell, ClipboardList, KitchenSink, Droplets, Scale, BookOpen, Home } from 'lucide-react'
import { logout } from '@/store/slices/authSlice'

interface LayoutProps {
  children: ReactNode
}

const navItems = [
  { name: 'Dashboard', href: '/', icon: Home },
  { name: 'Nutrition', href: '/nutrition', icon: HeartPulse },
  { name: 'Foods', href: '/foods', icon: Plate },
  { name: 'Diet Plan', href: '/diet', icon: ClipboardList },
  { name: 'Meals', href: '/meals', icon: KitchenSink },
  { name: 'Water', href: '/water', icon: Droplets },
  { name: 'Weight', href: '/weight', icon: Scale },
  { name: 'Recipes', href: '/recipes', icon: BookOpen },
  { name: 'Groceries', href: '/groceries', icon: BookOpen },
  { name: 'Notifications', href: '/notifications', icon: Bell },
  { name: 'Admin', href: '/admin', icon: ShieldCheck },
]

export default function Layout({ children }: LayoutProps) {
  const { user } = useSelector((state: RootState) => state.auth)
  const location = useLocation()
  const navigate = useNavigate()
  const dispatch = useDispatch()

  const isAdmin = user?.role === 'admin'

  return (
    <div className="flex h-screen overflow-hidden">
      <aside className="hidden md:flex md:w-64 flex-col border-r border-gray-200 bg-white">
        <div className="p-6 border-b border-gray-200">
          <Link to="/" className="flex items-center gap-2">
            <div className="w-8 h-8 rounded-lg bg-primary-600 flex items-center justify-center text-white">
              <HeartPulse className="w-5 h-5" />
            </div>
            <span className="font-bold text-xl tracking-tight">DietPlanner</span>
          </Link>
        </div>
        <nav className="flex-1 overflow-y-auto p-4 space-y-1">
          {navItems.map((item) => {
            if (item.name === 'Admin' && !isAdmin) return null
            const Icon = item.icon
            const isActive = location.pathname === item.href || (item.href !== '/' && location.pathname.startsWith(item.href))
            return (
              <Link
                key={item.name}
                to={item.href}
                className={`flex items-center gap-3 px-3 py-2 rounded-md text-sm font-medium transition-colors ${
                  isActive ? 'bg-primary-50 text-primary-600' : 'text-gray-600 hover:bg-gray-100 hover:text-gray-900'
                }`}
              >
                <Icon className="w-5 h-5" />
                {item.name}
              </Link>
            )
          })}
        </nav>
        <div className="p-4 border-t border-gray-200">
          <button
            onClick={() => { dispatch(logout()); navigate('/login') }}
            className="flex items-center gap-3 w-full px-3 py-2 text-sm font-medium text-gray-600 rounded-md hover:bg-gray-100 hover:text-gray-900 transition-colors"
          >
            <LogOut className="w-4 h-4" />
            Sign out
          </button>
        </div>
      </aside>

      <div className="flex-1 flex flex-col overflow-hidden">
        <header className="sticky top-0 z-20 flex items-center justify-between px-6 py-4 border-b border-gray-200 bg-white">
          <div className="flex items-center gap-4">
            <button
              className="md:hidden p-2 text-gray-600 hover:bg-gray-100 rounded-md"
              aria-label="Toggle sidebar"
            >
              <Menu className="w-5 h-5" />
            </button>
            <h1 className="text-lg font-semibold text-gray-900">Diet Planner</h1>
          </div>
          <div className="flex items-center gap-4">
            <div className="flex items-center gap-2">
              <User className="w-5 h-5 text-gray-500" />
              <span className="hidden sm:block text-sm font-medium text-gray-700">{user?.username || 'User'}</span>
            </div>
            <div className="w-8 h-8 rounded-full bg-primary-100 flex items-center justify-center text-primary-600 font-semibold text-sm">
              {user?.username?.charAt(0).toUpperCase() || 'U'}
            </div>
          </div>
        </header>

        <main className="flex-1 overflow-y-auto p-6">
          {children}
        </main>
      </div>
    </div>
  )
}
