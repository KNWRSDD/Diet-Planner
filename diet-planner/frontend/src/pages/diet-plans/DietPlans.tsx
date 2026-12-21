import React, { useState } from 'react';
import Navigation from '../../components/Navigation';

function DietPlans() {
    const [showCreate, setShowCreate] = useState(false);

    return (
        <div className="min-h-screen bg-background">
            <Navigation />
            <main className="max-w-7xl mx-auto p-6">
                <h1 className="text-3xl font-bold mb-6">Diet Plans</h1>
                <div className="mb-4 flex gap-2">
                    <button className="px-4 py-2 bg-primary text-primary-foreground rounded-md hover:opacity-90">
                        + Create Plan
                    </button>
                </div>
                <div className="bg-card p-6 rounded-lg shadow">
                    <p>Your diet plans will appear here. Each plan can include foods from the database.</p>
                </div>
            </main>
        </div>
    );
}

export default DietPlans;