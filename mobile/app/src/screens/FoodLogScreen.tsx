import { View, Text, SafeAreaView, ScrollView, StyleSheet, StatusBar, TouchableOpacity } from 'react-native'
import React, { useEffect } from 'react'
import { useSelector, useDispatch } from 'react-redux'
import { RootState } from '@/store/index'
import { fetchTodayMeals } from '@/store/slices/mealSlice'
import { Utensils, Plus, ChevronRight, Flame } from 'lucide-react-native'

export function FoodLogScreen() {
  const dispatch = useDispatch<any>()
  const { user } = useSelector((state: RootState) => state.auth)
  const { todaySummary, isLoading } = useSelector((state: RootState) => state.meal)

  useEffect(() => {
    if (user?.id) {
      dispatch(fetchTodayMeals(user.id))
    }
  }, [dispatch, user?.id])

  const mealTypes = [
    { title: 'Breakfast', icon: '☀️', calories: 450 },
    { title: 'Lunch', icon: '🥗', calories: 650 },
    { title: 'Dinner', icon: '🍲', calories: 550 },
    { title: 'Snacks', icon: '🍎', calories: 200 },
  ]

  return (
    <SafeAreaView style={styles.container}>
      <StatusBar barStyle="dark-content" backgroundColor="#f0fdf4" />
      <ScrollView contentContainerStyle={styles.scrollContent}>
        <View style={styles.header}>
          <View>
            <Text style={styles.title}>Food Log</Text>
            <Text style={styles.subtitle}>Track your daily nutrition</Text>
          </View>
          <TouchableOpacity style={styles.addButton}>
            <Plus size={20} color="#ffffff" />
            <Text style={styles.addButtonText}>Add Food</Text>
          </TouchableOpacity>
        </View>

        <View style={styles.summaryCard}>
          <View style={styles.summaryItem}>
            <Text style={styles.summaryLabel}>Total Consumed</Text>
            <Text style={styles.summaryValue}>{todaySummary?.total_calories || 1850} <Text style={styles.summaryUnit}>kcal</Text></Text>
          </View>
          <View style={styles.summaryDivider} />
          <View style={styles.summaryItem}>
            <Text style={styles.summaryLabel}>Remaining</Text>
            <Text style={styles.summaryValueTarget}>350 <Text style={styles.summaryUnit}>kcal</Text></Text>
          </View>
        </View>

        <View style={styles.sectionHeader}>
          <Text style={styles.sectionTitle}>Today's Meals</Text>
          <Text style={styles.dateText}>Dec 21, 2026</Text>
        </View>

        <View style={styles.mealList}>
          {mealTypes.map((meal) => (
            <TouchableOpacity key={meal.title} style={styles.mealCard}>
              <View style={styles.mealLeft}>
                <Text style={styles.mealEmoji}>{meal.icon}</Text>
                <View>
                  <Text style={styles.mealTitle}>{meal.title}</Text>
                  <Text style={styles.mealSubtext}>No items logged yet</Text>
                </View>
              </View>
              <View style={styles.mealRight}>
                <View style={styles.calorieBadge}>
                  <Flame size={12} color="#16a34a" />
                  <Text style={styles.calorieText}>{meal.calories} kcal</Text>
                </View>
                <ChevronRight size={18} color="#94a3b8" />
              </View>
            </TouchableOpacity>
          ))}
        </View>
      </ScrollView>
    </SafeAreaView>
  )
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#f0fdf4' },
  scrollContent: { padding: 20, paddingBottom: 40 },
  header: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', marginBottom: 20 },
  title: { fontSize: 24, fontWeight: '700', color: '#166534' },
  subtitle: { fontSize: 14, color: '#15803d', marginTop: 2 },
  addButton: { flexDirection: 'row', alignItems: 'center', backgroundColor: '#16a34a', paddingHorizontal: 14, paddingVertical: 8, borderRadius: 10, gap: 6 },
  addButtonText: { color: '#ffffff', fontWeight: '600', fontSize: 14 },
  summaryCard: { flexDirection: 'row', backgroundColor: '#ffffff', borderRadius: 16, padding: 20, borderWidth: 1, borderColor: '#bbf7d0', marginBottom: 24, alignItems: 'center', shadowColor: '#16a34a', shadowOffset: { width: 0, height: 2 }, shadowOpacity: 0.05, shadowRadius: 8, elevation: 2 },
  summaryItem: { flex: 1, alignItems: 'center' },
  summaryLabel: { fontSize: 12, color: '#15803d', marginBottom: 4, fontWeight: '500' },
  summaryValue: { fontSize: 24, fontWeight: '700', color: '#166534' },
  summaryValueTarget: { fontSize: 24, fontWeight: '700', color: '#16a34a' },
  summaryUnit: { fontSize: 14, fontWeight: '500' },
  summaryDivider: { width: 1, height: '80%', backgroundColor: '#bbf7d0' },
  sectionHeader: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12 },
  sectionTitle: { fontSize: 16, fontWeight: '600', color: '#166534' },
  dateText: { fontSize: 13, color: '#15803d' },
  mealList: { gap: 12 },
  mealCard: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', backgroundColor: '#ffffff', padding: 16, borderRadius: 16, borderWidth: 1, borderColor: '#bbf7d0', shadowColor: '#16a34a', shadowOffset: { width: 0, height: 1 }, shadowOpacity: 0.03, shadowRadius: 4, elevation: 1 },
  mealLeft: { flexDirection: 'row', alignItems: 'center', gap: 12 },
  mealEmoji: { fontSize: 24 },
  mealTitle: { fontSize: 16, fontWeight: '600', color: '#166534', marginBottom: 2 },
  mealSubtext: { fontSize: 13, color: '#94a3b8' },
  mealRight: { flexDirection: 'row', alignItems: 'center', gap: 10 },
  calorieBadge: { flexDirection: 'row', alignItems: 'center', backgroundColor: '#dcfce7', paddingHorizontal: 8, paddingVertical: 4, borderRadius: 6, gap: 4 },
  calorieText: { fontSize: 12, fontWeight: '600', color: '#16a34a' },
})

export default FoodLogScreen