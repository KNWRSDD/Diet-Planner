import React from 'react';
import Navigation from '../components/Navigation';

function Dashboard() {
    return (
        <div className="min-h-screen bg-background">
            <Navigation />
            <main className="max-w-7xl mx-auto p-6">
                <h1 className="text-3xl font-bold mb-6">Welcome to Diet Planner</h1>
                <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                    <div className="bg-card p-6 rounded-lg shadow">
                        <h2 className="text-lg font-semibold mb-2">Today's Progress</h2>
                        <p className="text-3xl font-bold text-primary">0/100%</p>
                    </div>
                    <div className="bg-card p-6 rounded-lg shadow">
                        <h2 className="text-lg font-semibold mb-2">Calories Remaining</h2>
                        <p className="text-3xl font-bold text-primary">0</p>
                    </div>
                    <div className="bg-card p-6 rounded-lg shadow">
                        <h2 className="text-lg font-semibold mb-2">Water Intake</h2>
                        <p className="text-3xl font-bold">0/2000ml</p>
                    </div>
                </div>
            </main>
        </div>
    );
}

export default Dashboard;