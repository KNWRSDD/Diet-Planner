import { createBrowserRouter, RouterProvider, Navigate } from 'react-router-dom'
import Layout from '@/components/layout/Layout'
import LoginPage from '@/pages/auth/LoginPage'
import RegisterPage from '@/pages/auth/RegisterPage'
import DashboardPage from '@/pages/dashboard/DashboardPage'
import ProfilePage from '@/pages/profile/ProfilePage'
import NutritionPage from '@/pages/nutrition/NutritionPage'
import FoodPage from '@/pages/food/FoodPage'
import DietPage from '@/pages/diet/DietPage'
import MealsPage from '@/pages/meals/MealsPage'
import WaterPage from '@/pages/water/WaterPage'
import WeightPage from '@/pages/weight/WeightPage'
import RecipesPage from '@/pages/recipes/RecipesPage'
import GroceriesPage from '@/pages/groceries/GroceriesPage'
import NotificationsPage from '@/pages/notifications/NotificationsPage'
import AdminPage from '@/pages/admin/AdminPage'
import { useSelector } from 'react-redux'
import { RootState } from '@/store/index'

const ProtectedRoute = ({ children }: { children: React.ReactNode }) => {
  const { isAuthenticated } = useSelector((state: RootState) => state.auth)
  return isAuthenticated ? children : <Navigate to="/login" replace />
}

const GuestRoute = ({ children }: { children: React.ReactNode }) => {
  const { isAuthenticated } = useSelector((state: RootState) => state.auth)
  return isAuthenticated ? <Navigate to="/" replace /> : children
}

const router = createBrowserRouter([
  {
    path: '/',
    element: <ProtectedRoute><Layout /></ProtectedRoute>,
    children: [
      { index: true, element: <DashboardPage /> },
      { path: 'profile', element: <ProfilePage /> },
      { path: 'nutrition', element: <NutritionPage /> },
      { path: 'foods', element: <FoodPage /> },
      { path: 'diet', element: <DietPage /> },
      { path: 'meals', element: <MealsPage /> },
      { path: 'water', element: <WaterPage /> },
      { path: 'weight', element: <WeightPage /> },
      { path: 'recipes', element: <RecipesPage /> },
      { path: 'groceries', element: <GroceriesPage /> },
      { path: 'notifications', element: <NotificationsPage /> },
      { path: 'admin', element: <AdminPage /> },
    ],
  },
  {
    path: '/login',
    element: <GuestRoute><LoginPage /></GuestRoute>,
  },
  {
    path: '/register',
    element: <GuestRoute><RegisterPage /></GuestRoute>,
  },
])

function App() {
  return <RouterProvider router={router} />
}

export default App
