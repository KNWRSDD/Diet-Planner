import React, { useState } from 'react';
import Navigation from '../components/Navigation';

function Profile() {
    const [profile, setProfile] = useState({
        age: '',
        sex: 'female',
        height_cm: '',
        current_weight_kg: '',
        target_weight_kg: '',
        activity_level: 'light',
        fitness_goal: 'weight_loss',
    });

    return (
        <div className="min-h-screen bg-background">
            <Navigation />
            <main className="max-w-7xl mx-auto p-6">
                <h1 className="text-3xl font-bold mb-6">Profile</h1>
                <div className="bg-card p-6 rounded-lg shadow">
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                        <div>
                            <label className="block text-sm font-medium mb-1">Age</label>
                            <input type="number" className="w-full px-3 py-2 border rounded-md" value={profile.age} />
                        </div>
                        <div>
                            <label className="block text-sm font-medium mb-1">Sex</label>
                            <select className="w-full px-3 py-2 border rounded-md" value={profile.sex}>
                                <option value="male">Male</option>
                                <option value="female">Female</option>
                            </select>
                        </div>
                        <div>
                            <label className="block text-sm font-medium mb-1">Height (cm)</label>
                            <input type="number" className="w-full px-3 py-2 border rounded-md" value={profile.height_cm} />
                        </div>
                        <div>
                            <label className="block text-sm font-medium mb-1">Current Weight (kg)</label>
                            <input type="number" className="w-full px-3 py-2 border rounded-md" value={profile.current_weight_kg} />
                        </div>
                        <div>
                            <label className="block text-sm font-medium mb-1">Target Weight (kg)</label>
                            <input type="number" className="w-full px-3 py-2 border rounded-md" value={profile.target_weight_kg} />
                        </div>
                        <div>
                            <label className="block text-sm font-medium mb-1">Activity Level</label>
                            <select className="w-full px-3 py-2 border rounded-md" value={profile.activity_level}>
                                <option value="sedentary">Sedentary</option>
                                <option value="light">Light</option>
                                <option value="moderate">Moderate</option>
                                <option value="active">Active</option>
                                <option value="very_active">Very Active</option>
                            </select>
                        </div>
                        <div>
                            <label className="block text-sm font-medium mb-1">Fitness Goal</label>
                            <select className="w-full px-3 py-2 border rounded-md" value={profile.fitness_goal}>
                                <option value="weight_loss">Weight Loss</option>
                                <option value="muscle_gain">Muscle Gain</option>
                                <option value="maintenance">Maintenance</option>
                            </select>
                        </div>
                    </div>
                </div>
            </main>
        </div>
    );
}

export default Profile;