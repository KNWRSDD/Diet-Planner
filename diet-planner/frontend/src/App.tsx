import React from 'react';
import { Routes, Route, Navigate } from 'react-router-dom';
import { useAppSelector } from './store/store';
import Login from './pages/auth/Login';
import Register from './pages/auth/Register';
import Dashboard from './pages/Dashboard';
import Profile from './pages/Profile';
import Nutrition from './pages/Nutrition';
import Foods from './pages/foods/Foods';
import Recipes from './pages/recipes/Recipes';
import DietPlans from './pages/diet-plans/DietPlans';
import Tracking from './pages/tracking/Tracking';
import Trainer from './pages/trainer/Trainer';
import Admin from './pages/admin/Admin';

function App() {
    const token = useAppSelector((state) => state.auth.token);

    return (
        <div className="min-h-screen bg-gray-50">
            <Routes>
                <Route path="/" element={<Navigate to="/dashboard" />} />
                <Route path="/login" element={!token ? <Login /> : <Navigate to="/dashboard" />} />
                <Route path="/register" element={!token ? <Register /> : <Navigate to="/dashboard" />} />

                {token ? (
                    <>
                        <Route path="/dashboard" element={<Dashboard />} />
                        <Route path="/profile" element={<Profile />} />
                        <Route path="/nutrition" element={<Nutrition />} />
                        <Route path="/foods" element={<Foods />} />
                        <Route path="/recipes" element={<Recipes />} />
                        <Route path="/diet-plans" element={<DietPlans />} />
                        <Route path="/tracking" element={<Tracking />} />
                        <Route path="/trainer" element={<Trainer />} />
                        <Route path="/admin" element={<Admin />} />
                    </>
                ) : (
                    <Route path="/*" element={<Navigate to="/login" />} />
                )}
            </Routes>
        </div>
    );
}

export default App;