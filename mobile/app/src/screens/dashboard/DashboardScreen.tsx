import { View, Text, SafeAreaView, ScrollView, StyleSheet, StatusBar, TouchableOpacity } from 'react-native'
import React, { useEffect } from 'react'
import { useSelector, useDispatch } from 'react-redux'
import { RootState } from '@/store/index'
import { fetchTodayMeals } from '@/store/slices/mealSlice'
import { fetchTodayWater } from '@/store/slices/waterSlice'
import { Flame, Droplets, Award, ArrowUpRight } from 'lucide-react-native'

export function DashboardScreen() {
  const dispatch = useDispatch<any>()
  const { user } = useSelector((state: RootState) => state.auth)
  const { todaySummary } = useSelector((state: RootState) => state.meal)
  const waterData = useSelector((state: RootState) => state.water.today)

  useEffect(() => {
    if (user?.id) {
      dispatch(fetchTodayMeals(user.id))
      dispatch(fetchTodayWater(user.id))
    }
  }, [dispatch, user?.id])

  const calories = todaySummary?.total_calories || 1850
  const protein = todaySummary?.total_protein || 120
  const carbs = todaySummary?.total_carbs || 210
  const fat = todaySummary?.total_fat || 65
  const water = waterData?.total_ml || 1500
  const waterGoal = 2500

  return (
    <SafeAreaView style={styles.container}>
      <StatusBar barStyle="dark-content" backgroundColor="#f0fdf4" />
      <ScrollView contentContainerStyle={styles.scrollContent}>
        <View style={styles.header}>
          <View>
            <Text style={styles.greeting}>Welcome back,</Text>
            <Text style={styles.username}>{user?.first_name || user?.username || 'Explorer'}</Text>
          </View>
          <View style={styles.badge}>
            <Award size={18} color="#16a34a" />
            <Text style={styles.badgeText}>Active Plan</Text>
          </View>
        </View>

        <View style={styles.mainCard}>
          <View style={styles.mainCardHeader}>
            <View style={styles.iconContainer}>
              <Flame size={24} color="#16a34a" />
            </View>
            <Text style={styles.cardTitle}>Today's Calories</Text>
          </View>
          <View style={styles.caloriesContent}>
            <Text style={styles.caloriesValue}>{calories}</Text>
            <Text style={styles.caloriesUnit}>/ 2,200 kcal</Text>
          </View>
          <View style={styles.progressBarBg}>
            <View style={[styles.progressBarFill, { width: `${Math.min(100, (calories / 2200) * 100)}%` }]} />
          </View>
        </View>

        <View style={styles.grid}>
          <View style={styles.subCard}>
            <Text style={styles.subCardLabel}>Protein</Text>
            <Text style={styles.subCardValue}>{protein}g</Text>
            <Text style={styles.subCardTarget}>Target: 140g</Text>
          </View>
          <View style={styles.subCard}>
            <Text style={styles.subCardLabel}>Carbs</Text>
            <Text style={styles.subCardValue}>{carbs}g</Text>
            <Text style={styles.subCardTarget}>Target: 220g</Text>
          </View>
          <View style={styles.subCard}>
            <Text style={styles.subCardLabel}>Fat</Text>
            <Text style={styles.subCardValue}>{fat}g</Text>
            <Text style={styles.subCardTarget}>Target: 60g</Text>
          </View>
        </View>

        <View style={styles.waterCard}>
          <View style={styles.waterHeader}>
            <View style={styles.waterInfo}>
              <Droplets size={22} color="#0284c7" />
              <View style={styles.waterTextContainer}>
                <Text style={styles.waterTitle}>Water Intake</Text>
                <Text style={styles.waterSubtitle}>{water} ml of {waterGoal} ml</Text>
              </View>
            </View>
            <TouchableOpacity style={styles.waterButton}>
              <ArrowUpRight size={18} color="#0284c7" />
            </TouchableOpacity>
          </View>
          <View style={styles.progressBarBg}>
            <View style={[styles.waterProgressFill, { width: `${Math.min(100, (water / waterGoal) * 100)}%` }]} />
          </View>
        </View>
      </ScrollView>
    </SafeAreaView>
  )
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#f0fdf4' },
  scrollContent: { padding: 20, paddingBottom: 40 },
  header: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 },
  greeting: { fontSize: 14, color: '#15803d' },
  username: { fontSize: 22, fontWeight: '700', color: '#166534' },
  badge: { flexDirection: 'row', alignItems: 'center', backgroundColor: '#dcfce7', paddingHorizontal: 12, paddingVertical: 6, borderRadius: 20, gap: 6 },
  badgeText: { fontSize: 13, fontWeight: '600', color: '#16a34a' },
  mainCard: { backgroundColor: '#ffffff', borderRadius: 16, padding: 20, borderWidth: 1, borderColor: '#bbf7d0', marginBottom: 16, shadowColor: '#16a34a', shadowOffset: { width: 0, height: 2 }, shadowOpacity: 0.05, shadowRadius: 8, elevation: 2 },
  mainCardHeader: { flexDirection: 'row', alignItems: 'center', marginBottom: 16, gap: 12 },
  iconContainer: { width: 40, height: 40, borderRadius: 20, backgroundColor: '#dcfce7', alignItems: 'center', justifyContent: 'center' },
  cardTitle: { fontSize: 16, fontWeight: '600', color: '#166534' },
  caloriesContent: { flexDirection: 'row', alignItems: 'baseline', marginBottom: 12 },
  caloriesValue: { fontSize: 36, fontWeight: '700', color: '#166534' },
  caloriesUnit: { fontSize: 15, color: '#15803d', marginLeft: 6 },
  progressBarBg: { height: 8, backgroundColor: '#f0fdf4', borderRadius: 4, overflow: 'hidden' },
  progressBarFill: { height: '100%', backgroundColor: '#16a34a', borderRadius: 4 },
  waterProgressFill: { height: '100%', backgroundColor: '#0284c7', borderRadius: 4 },
  grid: { flexDirection: 'row', gap: 12, marginBottom: 16 },
  subCard: { flex: 1, backgroundColor: '#ffffff', borderRadius: 16, padding: 16, borderWidth: 1, borderColor: '#bbf7d0', alignItems: 'center' },
  subCardLabel: { fontSize: 13, color: '#15803d', marginBottom: 4, fontWeight: '500' },
  subCardValue: { fontSize: 20, fontWeight: '700', color: '#166534', marginBottom: 2 },
  subCardTarget: { fontSize: 11, color: '#94a3b8' },
  waterCard: { backgroundColor: '#ffffff', borderRadius: 16, padding: 20, borderWidth: 1, borderColor: '#bbf7d0', shadowColor: '#16a34a', shadowOffset: { width: 0, height: 2 }, shadowOpacity: 0.05, shadowRadius: 8, elevation: 2 },
  waterHeader: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 },
  waterInfo: { flexDirection: 'row', alignItems: 'center', gap: 12 },
  waterTextContainer: { gap: 2 },
  waterTitle: { fontSize: 16, fontWeight: '600', color: '#166534' },
  waterSubtitle: { fontSize: 13, color: '#15803d' },
  waterButton: { width: 36, height: 36, borderRadius: 18, backgroundColor: '#e0f2fe', alignItems: 'center', justifyContent: 'center' },
})

export default DashboardScreen