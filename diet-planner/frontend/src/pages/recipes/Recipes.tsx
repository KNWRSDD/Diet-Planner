import React, { useState } from 'react';
import Navigation from '../../components/Navigation';

function Recipes() {
    const [search, setSearch] = useState('');

    return (
        <div className="min-h-screen bg-background">
            <Navigation />
            <main className="max-w-7xl mx-auto p-6">
                <h1 className="text-3xl font-bold mb-6">My Recipes</h1>
                <div className="mb-4 flex gap-2">
                    <input
                        type="text"
                        placeholder="Search recipes..."
                        className="flex-1 md:max-w-sm px-3 py-2 border rounded-md"
                        value={search}
                        onChange={(e) => setSearch(e.target.value)}
                    />
                    <button className="px-4 py-2 bg-primary text-primary-foreground rounded-md hover:opacity-90">
                        + New Recipe
                    </button>
                </div>
                <div className="bg-card p-6 rounded-lg shadow">
                    <p>Your recipes will appear here. Recipes auto-calculate nutrition per serving.</p>
                </div>
            </main>
        </div>
    );
}

export default Recipes;