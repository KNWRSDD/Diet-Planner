import React, { useState } from 'react';
import Navigation from '../../components/Navigation';

function Tracking() {
    const [selectedDate, setSelectedDate] = useState(new Date().toISOString().split('T')[0]);

    return (
        <div className="min-h-screen bg-background">
            <Navigation />
            <main className="max-w-7xl mx-auto p-6">
                <h1 className="text-3xl font-bold mb-6">Daily Tracking</h1>
                <div className="mb-4">
                    <input
                        type="date"
                        className="px-3 py-2 border rounded-md"
                        value={selectedDate}
                        onChange={(e) => setSelectedDate(e.target.value)}
                    />
                </div>
                <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                    <div className="bg-card p-6 rounded-lg shadow">
                        <h2 className="text-xl font-semibold mb-4">Meals</h2>
                        <p>Meal tracking interface</p>
                    </div>
                    <div className="bg-card p-6 rounded-lg shadow">
                        <h2 className="text-xl font-semibold mb-4">Water</h2>
                        <p>0 / 2000 ml</p>
                    </div>
                    <div className="bg-card p-6 rounded-lg shadow">
                        <h2 className="text-xl font-semibold mb-4">Weight</h2>
                        <p>Tracking history chart</p>
                    </div>
                </div>
            </main>
        </div>
    );
}

export default Tracking;