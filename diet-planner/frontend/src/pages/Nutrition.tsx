import React from 'react';
import Navigation from '../components/Navigation';

function Nutrition() {
    const targets = {
        calories: 2000,
        protein_g: 150,
        carbs_g: 250,
        fat_g: 67,
    };

    const current = {
        calories: 1800,
        protein_g: 130,
        carbs_g: 220,
        fat_g: 60,
    };

    return (
        <div className="min-h-screen bg-background">
            <Navigation />
            <main className="max-w-7xl mx-auto p-6">
                <h1 className="text-3xl font-bold mb-6">Nutrition Targets</h1>
                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                    <div className="bg-card p-6 rounded-lg shadow">
                        <h2 className="text-xl font-semibold mb-4">Daily Targets</h2>
                        <div className="space-y-3">
                            <div>
                                <div className="flex justify-between">
                                    <span>Calories</span>
                                    <span className="font-bold">{targets.calories} kcal</span>
                                </div>
                                <div className="w-full bg-muted rounded-full h-2 mt-1">
                                    <div className="bg-primary h-2 rounded-full" style={{ width: `${(current.calories / targets.calories) * 100}%` }}></div>
                                </div>
                            </div>
                            <div>
                                <div className="flex justify-between">
                                    <span>Protein</span>
                                    <span className="font-bold">{current.protein_g}g / {targets.protein_g}g</span>
                                </div>
                                <div className="w-full bg-muted rounded-full h-2 mt-1">
                                    <div className="bg-primary h-2 rounded-full" style={{ width: `${(current.protein_g / targets.protein_g) * 100}%` }}></div>
                                </div>
                            </div>
                            <div>
                                <div className="flex justify-between">
                                    <span>Carbs</span>
                                    <span className="font-bold">{current.carbs_g}g / {targets.carbs_g}g</span>
                                </div>
                                <div className="w-full bg-muted rounded-full h-2 mt-1">
                                    <div className="bg-primary h-2 rounded-full" style={{ width: `${(current.carbs_g / targets.carbs_g) * 100}%` }}></div>
                                </div>
                            </div>
                            <div>
                                <div className="flex justify-between">
                                    <span>Fat</span>
                                    <span className="font-bold">{current.fat_g}g / {targets.fat_g}g</span>
                                </div>
                                <div className="w-full bg-muted rounded-full h-2 mt-1">
                                    <div className="bg-primary h-2 rounded-full" style={{ width: `${(current.fat_g / targets.fat_g) * 100}%` }}></div>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div className="bg-card p-6 rounded-lg shadow">
                        <h2 className="text-xl font-semibold mb-4">Today's Progress</h2>
                        <p>Your progress tracking will appear here.</p>
                    </div>
                </div>
            </main>
        </div>
    );
}

export default Nutrition;