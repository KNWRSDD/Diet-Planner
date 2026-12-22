import React from 'react';
import { Link, useLocation } from 'react-router-dom';

const navItems = [
    { name: 'Dashboard', path: '/dashboard', icon: '🏠' },
    { name: 'Profile', path: '/profile', icon: '👤' },
    { name: 'Nutrition', path: '/nutrition', icon: '🥗' },
    { name: 'Foods', path: '/foods', icon: '🍎' },
    { name: 'Recipes', path: '/recipes', icon: '🍳' },
    { name: 'Diet Plans', path: '/diet-plans', icon: '📋' },
    { name: 'Tracking', path: '/tracking', icon: '📊' },
    { name: 'Trainer', path: '/trainer', icon: '👨‍🏫' },
    { name: 'Admin', path: '/admin', icon: '⚙️' },
];

function Navigation() {
    const location = useLocation();
    const isAdmin = location.pathname.startsWith('/admin');
    const isTrainer = location.pathname.startsWith('/trainer');

    return (
        <nav className="bg-card border-b border-border px-4 py-3">
            <div className="max-w-7xl mx-auto flex items-center justify-between">
                <Link to="/dashboard" className="text-xl font-bold text-primary">
                    Diet Planner
                </Link>
                <div className="flex space-x-2">
                    {navItems.map((item) => {
                        // Hide Admin for non-admins
                        if (item.name === 'Admin' && !isAdmin) continue;
                        // Hide Trainer for users (clients see it, trainers see connections)
                        if (item.name === 'Trainer' && location.pathname !== '/trainer') return null;

                        const isActive = location.pathname === item.path;
                        return (
                            <Link
                                key={item.name}
                                to={item.path}
                                className={`px-3 py-1 rounded-md text-sm font-medium transition-colors
                                    ${isActive
                                        ? 'bg-primary text-primary-foreground'
                                        : 'text-muted-foreground hover:bg-muted hover:text-foreground'
                                    }`}
                            >
                                {item.icon} {item.name}
                            </Link>
                        );
                    })}
                </div>
            </div>
        </nav>
    );
}

export default Navigation;