import { View, Text, SafeAreaView, ScrollView, StyleSheet, StatusBar, TouchableOpacity } from 'react-native'
import React, { useState } from 'react'
import { Droplets, Plus, CheckCircle2 } from 'lucide-react-native'

export function WaterScreen() {
  const [water, setWater] = useState(1500)
  const goal = 2500

  const addWater = (amount: number) => {
    setWater(prev => Math.min(goal, prev + amount))
  }

  return (
    <SafeAreaView style={styles.container}>
      <StatusBar barStyle="dark-content" backgroundColor="#f0fdf4" />
      <ScrollView contentContainerStyle={styles.scrollContent}>
        <View style={styles.header}>
          <Text style={styles.title}>Water Tracker</Text>
          <Text style={styles.subtitle}>Stay hydrated throughout the day</Text>
        </View>

        <View style={styles.mainCard}>
          <View style={styles.iconContainer}>
            <Droplets size={36} color="#0284c7" />
          </View>
          <Text style={styles.waterValue}>{water} <Text style={styles.waterUnit}>ml</Text></Text>
          <Text style={styles.waterGoalText}>Daily Goal: {goal} ml</Text>

          <View style={styles.progressBarBg}>
            <View style={[styles.progressBarFill, { width: `${Math.min(100, (water / goal) * 100)}%` }]} />
          </View>
        </View>

        <Text style={styles.sectionTitle}>Quick Add</Text>
        <View style={styles.buttonRow}>
          <TouchableOpacity style={styles.quickButton} onPress={() => addWater(250)}>
            <Plus size={20} color="#0284c7" />
            <Text style={styles.quickButtonText}>+250 ml</Text>
          </TouchableOpacity>
          <TouchableOpacity style={styles.quickButton} onPress={() => addWater(500)}>
            <Plus size={20} color="#0284c7" />
            <Text style={styles.quickButtonText}>+500 ml</Text>
          </TouchableOpacity>
        </View>

        {water >= goal && (
          <View style={styles.successBanner}>
            <CheckCircle2 size={20} color="#16a34a" />
            <Text style={styles.successText}>Congratulations! You reached your daily water goal.</Text>
          </View>
        )}
      </ScrollView>
    </SafeAreaView>
  )
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#f0fdf4' },
  scrollContent: { padding: 20, paddingBottom: 40 },
  header: { marginBottom: 24 },
  title: { fontSize: 24, fontWeight: '700', color: '#166534' },
  subtitle: { fontSize: 14, color: '#15803d', marginTop: 2 },
  mainCard: { backgroundColor: '#ffffff', borderRadius: 20, padding: 28, borderWidth: 1, borderColor: '#bbf7d0', alignItems: 'center', marginBottom: 24, shadowColor: '#16a34a', shadowOffset: { width: 0, height: 2 }, shadowOpacity: 0.05, shadowRadius: 8, elevation: 2 },
  iconContainer: { width: 72, height: 72, borderRadius: 36, backgroundColor: '#e0f2fe', alignItems: 'center', justifyContent: 'center', marginBottom: 16 },
  waterValue: { fontSize: 40, fontWeight: '700', color: '#0369a1', marginBottom: 4 },
  waterUnit: { fontSize: 20, fontWeight: '600' },
  waterGoalText: { fontSize: 14, color: '#64748b', marginBottom: 24 },
  progressBarBg: { width: '100%', height: 12, backgroundColor: '#f0fdf4', borderRadius: 6, overflow: 'hidden' },
  progressBarFill: { height: '100%', backgroundColor: '#0284c7', borderRadius: 6 },
  sectionTitle: { fontSize: 16, fontWeight: '600', color: '#166534', marginBottom: 12 },
  buttonRow: { flexDirection: 'row', gap: 12, marginBottom: 24 },
  quickButton: { flex: 1, flexDirection: 'row', backgroundColor: '#ffffff', borderWidth: 1, borderColor: '#bae6fd', borderRadius: 12, height: 52, alignItems: 'center', justifyContent: 'center', gap: 8, shadowColor: '#0284c7', shadowOffset: { width: 0, height: 1 }, shadowOpacity: 0.03, shadowRadius: 4, elevation: 1 },
  quickButtonText: { fontSize: 16, fontWeight: '600', color: '#0284c7' },
  successBanner: { flexDirection: 'row', alignItems: 'center', backgroundColor: '#dcfce7', padding: 16, borderRadius: 12, borderWidth: 1, borderColor: '#bbf7d0', gap: 10 },
  successText: { fontSize: 14, fontWeight: '500', color: '#166534', flex: 1 },
})

export default WaterScreen