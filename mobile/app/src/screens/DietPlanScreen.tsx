import { View, Text, SafeAreaView, ScrollView, StyleSheet, StatusBar, TouchableOpacity } from 'react-native'
import React, { useState } from 'react'
import { ClipboardList, ChevronDown, ChevronUp, Flame } from 'lucide-react-native'

export function DietPlanScreen() {
  const [expandedDay, setExpandedDay] = useState<string | null>('Monday')

  const days = [
    { day: 'Monday', calories: 2100, meals: ['Oats & Milk', 'Roti + Dal + Salad', 'Paneer Tikka + Rice'] },
    { day: 'Tuesday', calories: 2050, meals: ['Idli + Sambar', 'Quinoa + Veggies', 'Grilled Chicken / Tofu'] },
    { day: 'Wednesday', calories: 2150, meals: ['Poha + Peanuts', 'Roti + Paneer Curry', 'Soup + Salad'] },
    { day: 'Thursday', calories: 2000, meals: ['Smoothie Bowl', 'Brown Rice + Dal', 'Stir-fry Veggies'] },
    { day: 'Friday', calories: 2200, meals: ['Paratha + Curd', 'Multigrain Roti + Mixed Veg', 'Baked Fish / Paneer'] },
  ]

  return (
    <SafeAreaView style={styles.container}>
      <StatusBar barStyle="dark-content" backgroundColor="#f0fdf4" />
      <ScrollView contentContainerStyle={styles.scrollContent}>
        <View style={styles.header}>
          <Text style={styles.title}>Diet Plan</Text>
          <Text style={styles.subtitle}>Your assigned weekly schedule</Text>
        </View>

        <View style={styles.activePlanCard}>
          <ClipboardList size={24} color="#16a34a" />
          <View style={styles.planInfo}>
            <Text style={styles.planTitle}>Weight Loss & Tone</Text>
            <Text style={styles.planSubtitle}>Active • 2,100 kcal daily target</Text>
          </View>
        </View>

        <Text style={styles.sectionTitle}>Daily Breakdown</Text>
        <View style={styles.list}>
          {days.map((item) => {
            const isExpanded = expandedDay === item.day
            return (
              <View key={item.day} style={styles.dayCard}>
                <TouchableOpacity
                  style={styles.dayHeader}
                  onPress={() => setExpandedDay(isExpanded ? null : item.day)}
                >
                  <View style={styles.dayLeft}>
                    <Text style={styles.dayText}>{item.day}</Text>
                    <View style={styles.calorieBadge}>
                      <Flame size={12} color="#16a34a" />
                      <Text style={styles.calorieText}>{item.calories} kcal</Text>
                    </View>
                  </View>
                  {isExpanded ? <ChevronUp size={20} color="#15803d" /> : <ChevronDown size={20} color="#15803d" />}
                </TouchableOpacity>

                {isExpanded && (
                  <View style={styles.mealList}>
                    {item.meals.map((meal, idx) => (
                      <View key={idx} style={styles.mealRow}>
                        <View style={styles.bullet} />
                        <Text style={styles.mealText}>{meal}</Text>
                      </View>
                    ))}
                  </View>
                )}
              </View>
            )
          })}
        </View>
      </ScrollView>
    </SafeAreaView>
  )
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#f0fdf4' },
  scrollContent: { padding: 20, paddingBottom: 40 },
  header: { marginBottom: 20 },
  title: { fontSize: 24, fontWeight: '700', color: '#166534' },
  subtitle: { fontSize: 14, color: '#15803d', marginTop: 2 },
  activePlanCard: { flexDirection: 'row', alignItems: 'center', backgroundColor: '#ffffff', padding: 16, borderRadius: 16, borderWidth: 1, borderColor: '#bbf7d0', marginBottom: 24, gap: 14, shadowColor: '#16a34a', shadowOffset: { width: 0, height: 2 }, shadowOpacity: 0.05, shadowRadius: 8, elevation: 2 },
  planInfo: { flex: 1 },
  planTitle: { fontSize: 16, fontWeight: '700', color: '#166534', marginBottom: 2 },
  planSubtitle: { fontSize: 13, color: '#15803d' },
  sectionTitle: { fontSize: 16, fontWeight: '600', color: '#166534', marginBottom: 12 },
  list: { gap: 10 },
  dayCard: { backgroundColor: '#ffffff', borderRadius: 14, borderWidth: 1, borderColor: '#bbf7d0', overflow: 'hidden' },
  dayHeader: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', padding: 16 },
  dayLeft: { flexDirection: 'row', alignItems: 'center', gap: 12 },
  dayText: { fontSize: 16, fontWeight: '600', color: '#166534' },
  calorieBadge: { flexDirection: 'row', alignItems: 'center', backgroundColor: '#dcfce7', paddingHorizontal: 8, paddingVertical: 4, borderRadius: 6, gap: 4 },
  calorieText: { fontSize: 12, fontWeight: '600', color: '#16a34a' },
  mealList: { paddingHorizontal: 16, paddingBottom: 16, gap: 8, borderTopWidth: 1, borderTopColor: '#f0fdf4', paddingTop: 12 },
  mealRow: { flexDirection: 'row', alignItems: 'center', gap: 10 },
  bullet: { width: 6, height: 6, borderRadius: 3, backgroundColor: '#16a34a' },
  mealText: { fontSize: 14, color: '#15803d', fontWeight: '500' },
})

export default DietPlanScreen