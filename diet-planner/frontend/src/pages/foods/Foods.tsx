import React, { useState } from 'react';
import Navigation from '../../components/Navigation';

function Foods() {
    const [search, setSearch] = useState('');

    return (
        <div className="min-h-screen bg-background">
            <Navigation />
            <main className="max-w-7xl mx-auto p-6">
                <h1 className="text-3xl font-bold mb-6">Food Database</h1>
                <div className="mb-4">
                    <input
                        type="text"
                        placeholder="Search foods..."
                        className="w-full md:max-w-sm px-3 py-2 border rounded-md"
                        value={search}
                        onChange={(e) => setSearch(e.target.value)}
                    />
                </div>
                <div className="bg-card p-6 rounded-lg shadow">
                    <p>Food search results will appear here. Admins can add/edit foods.</p>
                </div>
            </main>
        </div>
    );
}

export default Foods;