import { View, Text, SafeAreaView, ScrollView, StyleSheet, StatusBar, TextInput, TouchableOpacity } from 'react-native'
import React, { useState } from 'react'
import { Scale, Plus, TrendingDown, Calendar } from 'lucide-react-native'

export function WeightScreen() {
  const [weight, setWeight] = useState('')
  const [entries, setEntries] = useState([
    { id: '1', date: 'Dec 21, 2026', weight: 74.5, change: '-0.5 kg' },
    { id: '2', date: 'Dec 14, 2026', weight: 75.0, change: '-0.3 kg' },
    { id: '3', date: 'Dec 07, 2026', weight: 75.3, change: '-0.7 kg' },
  ])

  const handleAddWeight = () => {
    if (!weight) return
    const newEntry = {
      id: Date.now().toString(),
      date: 'Today',
      weight: Number(weight),
      change: '-0.2 kg',
    }
    setEntries([newEntry, ...entries])
    setWeight('')
  }

  return (
    <SafeAreaView style={styles.container}>
      <StatusBar barStyle="dark-content" backgroundColor="#f0fdf4" />
      <ScrollView contentContainerStyle={styles.scrollContent}>
        <View style={styles.header}>
          <Text style={styles.title}>Weight Tracking</Text>
          <Text style={styles.subtitle}>Log your progress over time</Text>
        </View>

        <View style={styles.inputCard}>
          <View style={styles.inputHeader}>
            <Scale size={20} color="#16a34a" />
            <Text style={styles.inputCardTitle}>Log Today's Weight</Text>
          </View>
          <View style={styles.row}>
            <TextInput
              placeholder="e.g. 74.2"
              placeholderTextColor="#94a3b8"
              keyboardType="numeric"
              value={weight}
              onChangeText={setWeight}
              style={styles.input}
            />
            <TouchableOpacity style={styles.saveButton} onPress={handleAddWeight}>
              <Plus size={18} color="#ffffff" />
              <Text style={styles.saveButtonText}>Log</Text>
            </TouchableOpacity>
          </View>
        </View>

        <Text style={styles.sectionTitle}>Previous Entries</Text>
        <View style={styles.list}>
          {entries.map(entry => (
            <View key={entry.id} style={styles.entryCard}>
              <View style={styles.entryLeft}>
                <Calendar size={16} color="#15803d" />
                <Text style={styles.entryDate}>{entry.date}</Text>
              </View>
              <View style={styles.entryRight}>
                <Text style={styles.entryWeight}>{entry.weight} kg</Text>
                <View style={styles.changeBadge}>
                  <TrendingDown size={12} color="#16a34a" />
                  <Text style={styles.changeText}>{entry.change}</Text>
                </View>
              </View>
            </View>
          ))}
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
  inputCard: { backgroundColor: '#ffffff', borderRadius: 16, padding: 20, borderWidth: 1, borderColor: '#bbf7d0', marginBottom: 24, shadowColor: '#16a34a', shadowOffset: { width: 0, height: 2 }, shadowOpacity: 0.05, shadowRadius: 8, elevation: 2 },
  inputHeader: { flexDirection: 'row', alignItems: 'center', gap: 8, marginBottom: 12 },
  inputCardTitle: { fontSize: 16, fontWeight: '600', color: '#166534' },
  row: { flexDirection: 'row', gap: 12 },
  input: { flex: 1, backgroundColor: '#f8fafc', borderWidth: 1, borderColor: '#bbf7d0', borderRadius: 10, height: 48, paddingHorizontal: 16, fontSize: 16, color: '#166534' },
  saveButton: { flexDirection: 'row', backgroundColor: '#16a34a', borderRadius: 10, height: 48, paddingHorizontal: 20, alignItems: 'center', justifyContent: 'center', gap: 6 },
  saveButtonText: { color: '#ffffff', fontWeight: '600', fontSize: 15 },
  sectionTitle: { fontSize: 16, fontWeight: '600', color: '#166534', marginBottom: 12 },
  list: { gap: 10 },
  entryCard: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', backgroundColor: '#ffffff', padding: 16, borderRadius: 14, borderWidth: 1, borderColor: '#bbf7d0' },
  entryLeft: { flexDirection: 'row', alignItems: 'center', gap: 8 },
  entryDate: { fontSize: 14, fontWeight: '500', color: '#15803d' },
  entryRight: { flexDirection: 'row', alignItems: 'center', gap: 12 },
  entryWeight: { fontSize: 16, fontWeight: '700', color: '#166534' },
  changeBadge: { flexDirection: 'row', alignItems: 'center', backgroundColor: '#dcfce7', paddingHorizontal: 8, paddingVertical: 4, borderRadius: 6, gap: 4 },
  changeText: { fontSize: 12, fontWeight: '600', color: '#16a34a' },
})

export default WeightScreen