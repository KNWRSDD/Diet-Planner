import React, { useState } from 'react';
import Navigation from '../../components/Navigation';

function Trainer() {
    const [selectedView, setSelectedView] = useState<'clients' | 'requests'>('clients');

    return (
        <div className="min-h-screen bg-background">
            <Navigation />
            <main className="max-w-7xl mx-auto p-6">
                <h1 className="text-3xl font-bold mb-6">Trainer Dashboard</h1>
                <div className="mb-4 flex gap-2">
                    <button
                        className={`px-4 py-2 rounded-md ${
                            selectedView === 'clients'
                                ? 'bg-primary text-primary-foreground'
                                : 'bg-muted text-muted-foreground hover:bg-muted/80'
                        }`}
                        onClick={() => setSelectedView('clients')}
                    >
                        My Clients
                    </button>
                    <button
                        className={`px-4 py-2 rounded-md ${
                            selectedView === 'requests'
                                ? 'bg-primary text-primary-foreground'
                                : 'bg-muted text-muted-foreground hover:bg-muted/80'
                        }`}
                        onClick={() => setSelectedView('requests')}
                    >
                        New Requests
                    </button>
                </div>
                <div className="bg-card p-6 rounded-lg shadow">
                    {selectedView === 'clients' ? (
                        <p>Your connected clients will appear here.</p>
                    ) : (
                        <p>Pending trainer requests will appear here.</p>
                    )}
                </div>
            </main>
        </div>
    );
}

export default Trainer;