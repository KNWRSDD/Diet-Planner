import React, { useState } from 'react';
import Navigation from '../../components/Navigation';

function Admin() {
    const [selectedView, setSelectedView] = useState<'users' | 'stats'>('users');

    return (
        <div className="min-h-screen bg-background">
            <Navigation />
            <main className="max-w-7xl mx-auto p-6">
                <h1 className="text-3xl font-bold mb-6">Admin Dashboard</h1>
                <div className="mb-4 flex gap-2">
                    <button
                        className={`px-4 py-2 rounded-md ${
                            selectedView === 'users'
                                ? 'bg-primary text-primary-foreground'
                                : 'bg-muted text-muted-foreground hover:bg-muted/80'
                        }`}
                        onClick={() => setSelectedView('users')}
                    >
                        User Management
                    </button>
                    <button
                        className={`px-4 py-2 rounded-md ${
                            selectedView === 'stats'
                                ? 'bg-primary text-primary-foreground'
                                : 'bg-muted text-muted-foreground hover:bg-muted/80'
                        }`}
                        onClick={() => setSelectedView('stats')}
                    >
                        Platform Stats
                    </button>
                </div>
                <div className="bg-card p-6 rounded-lg shadow">
                    {selectedView === 'stats' ? (
                        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                            <div className="p-4 bg-muted rounded">
                                <p className="text-sm text-muted-foreground">Total Users</p>
                                <p className="text-2xl font-bold">0</p>
                            </div>
                            <div className="p-4 bg-muted rounded">
                                <p className="text-sm text-muted-foreground">Active Users</p>
                                <p className="text-2xl font-bold">0</p>
                            </div>
                            <div className="p-4 bg-muted rounded">
                                <p className="text-sm text-muted-foreground">Verified Users</p>
                                <p className="text-2xl font-bold">0</p>
                            </div>
                        </div>
                    ) : (
                        <p>User management interface with role promotion, status toggle, and search.</p>
                    )}
                </div>
            </main>
        </div>
    );
}

export default Admin;