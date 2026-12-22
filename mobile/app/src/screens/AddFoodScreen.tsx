import { View, Text, SafeAreaView, ScrollView, StyleSheet, StatusBar, TextInput, TouchableOpacity, FlatList } from 'react-native'
import React, { useState } from 'react'
import { useNavigation } from '@react-navigation/native'
import { Search, Plus, Check, Flame } from 'lucide-react-native'

export function AddFoodScreen() {
  const navigation = useNavigation()
  const [search, setSearch] = useState('')
  const [selectedFood, setSelectedFood] = useState<any>(null)
  const [quantity, setQuantity] = useState('100')

  const sampleFoods = [
    { id: '1', name: 'Roti (Chapati)', calories: 104, protein: 3.1, carbs: 18, fat: 2.2, serving: '1 piece (30g)' },
    { id: '2', name: 'Dal Tadka', calories: 150, protein: 8.5, carbs: 20, fat: 4.0, serving: '1 bowl (150g)' },
    { id: '3', name: 'Paneer Butter Masala', calories: 280, protein: 12.0, carbs: 10, fat: 22.0, serving: '1 cup (200g)' },
    { id: '4', name: 'Idli', calories: 58, protein: 2.0, carbs: 12, fat: 0.4, serving: '1 piece (40g)' },
    { id: '5', name: 'Chicken Biryani', calories: 350, protein: 18.0, carbs: 42, fat: 12.0, serving: '1 plate (250g)' },
  ]

  const filteredFoods = sampleFoods.filter(f => f.name.toLowerCase().includes(search.toLowerCase()))

  return (
    <SafeAreaView style={styles.container}>
      <StatusBar barStyle="dark-content" backgroundColor="#f0fdf4" />
      <View style={styles.header}>
        <Text style={styles.title}>Add Food</Text>
        <Text style={styles.subtitle}>Search and log your meal items</Text>
      </View>

      <View style={styles.searchContainer}>
        <Search size={20} color="#94a3b8" style={styles.searchIcon} />
        <TextInput
          placeholder="Search foods (roti, dal, paneer...)"
          placeholderTextColor="#94a3b8"
          value={search}
          onChangeText={setSearch}
          style={styles.searchInput}
        />
      </View>

      <ScrollView contentContainerStyle={styles.scrollContent}>
        {selectedFood ? (
          <View style={styles.selectedContainer}>
            <View style={styles.selectedHeader}>
              <Text style={styles.selectedTitle}>{selectedFood.name}</Text>
              <TouchableOpacity onPress={() => setSelectedFood(null)}>
                <Text style={styles.changeText}>Change</Text>
              </TouchableOpacity>
            </View>
            <Text style={styles.selectedServing}>Serving: {selectedFood.serving}</Text>

            <View style={styles.nutritionGrid}>
              <View style={styles.nutriBox}>
                <Text style={styles.nutriLabel}>Calories</Text>
                <Text style={styles.nutriVal}>{Math.round(selectedFood.calories * (Number(quantity) / 100))} kcal</Text>
              </View>
              <View style={styles.nutriBox}>
                <Text style={styles.nutriLabel}>Protein</Text>
                <Text style={styles.nutriVal}>{(selectedFood.protein * (Number(quantity) / 100)).toFixed(1)}g</Text>
              </View>
              <View style={styles.nutriBox}>
                <Text style={styles.nutriLabel}>Carbs</Text>
                <Text style={styles.nutriVal}>{(selectedFood.carbs * (Number(quantity) / 100)).toFixed(1)}g</Text>
              </View>
              <View style={styles.nutriBox}>
                <Text style={styles.nutriLabel}>Fat</Text>
                <Text style={styles.nutriVal}>{(selectedFood.fat * (Number(quantity) / 100)).toFixed(1)}g</Text>
              </View>
            </View>

            <View style={styles.qtyContainer}>
              <Text style={styles.qtyLabel}>Quantity (grams)</Text>
              <TextInput
                value={quantity}
                onChangeText={setQuantity}
                keyboardType="numeric"
                style={styles.qtyInput}
              />
            </View>

            <TouchableOpacity style={styles.saveButton} onPress={() => navigation.goBack()}>
              <Check size={20} color="#ffffff" />
              <Text style={styles.saveButtonText}>Save Food Entry</Text>
            </TouchableOpacity>
          </View>
        ) : (
          <View style={styles.foodList}>
            {filteredFoods.map(food => (
              <TouchableOpacity
                key={food.id}
                style={styles.foodCard}
                onPress={() => setSelectedFood(food)}
              >
                <View>
                  <Text style={styles.foodName}>{food.name}</Text>
                  <Text style={styles.foodServing}>{food.serving}</Text>
                </View>
                <View style={styles.foodRight}>
                  <View style={styles.calorieBadge}>
                    <Flame size={12} color="#16a34a" />
                    <Text style={styles.calorieText}>{food.calories} kcal</Text>
                  </View>
                  <Plus size={18} color="#16a34a" />
                </View>
              </TouchableOpacity>
            ))}
          </View>
        )}
      </ScrollView>
    </SafeAreaView>
  )
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#f0fdf4' },
  header: { paddingHorizontal: 20, paddingTop: 20, paddingBottom: 12 },
  title: { fontSize: 24, fontWeight: '700', color: '#166534' },
  subtitle: { fontSize: 14, color: '#15803d', marginTop: 2 },
  searchContainer: { flexDirection: 'row', alignItems: 'center', backgroundColor: '#ffffff', marginHorizontal: 20, borderWidth: 1, borderColor: '#bbf7d0', borderRadius: 12, paddingHorizontal: 12, marginBottom: 16 },
  searchIcon: { marginRight: 8 },
  searchInput: { flex: 1, height: 46, fontSize: 15, color: '#166534' },
  scrollContent: { paddingHorizontal: 20, paddingBottom: 40 },
  foodList: { gap: 10 },
  foodCard: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', backgroundColor: '#ffffff', padding: 16, borderRadius: 14, borderWidth: 1, borderColor: '#bbf7d0' },
  foodName: { fontSize: 16, fontWeight: '600', color: '#166534', marginBottom: 2 },
  foodServing: { fontSize: 12, color: '#94a3b8' },
  foodRight: { flexDirection: 'row', alignItems: 'center', gap: 12 },
  calorieBadge: { flexDirection: 'row', alignItems: 'center', backgroundColor: '#dcfce7', paddingHorizontal: 8, paddingVertical: 4, borderRadius: 6, gap: 4 },
  calorieText: { fontSize: 12, fontWeight: '600', color: '#16a34a' },
  selectedContainer: { backgroundColor: '#ffffff', borderRadius: 16, padding: 20, borderWidth: 1, borderColor: '#bbf7d0' },
  selectedHeader: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', marginBottom: 4 },
  selectedTitle: { fontSize: 20, fontWeight: '700', color: '#166534' },
  changeText: { fontSize: 14, fontWeight: '600', color: '#16a34a' },
  selectedServing: { fontSize: 13, color: '#94a3b8', marginBottom: 20 },
  nutritionGrid: { flexDirection: 'row', gap: 8, marginBottom: 20 },
  nutriBox: { flex: 1, backgroundColor: '#f0fdf4', padding: 10, borderRadius: 10, alignItems: 'center', borderWidth: 1, borderColor: '#bbf7d0' },
  nutriLabel: { fontSize: 11, color: '#15803d', marginBottom: 4 },
  nutriVal: { fontSize: 14, fontWeight: '700', color: '#166534' },
  qtyContainer: { marginBottom: 20 },
  qtyLabel: { fontSize: 14, fontWeight: '600', color: '#166534', marginBottom: 8 },
  qtyInput: { backgroundColor: '#f8fafc', borderWidth: 1, borderColor: '#bbf7d0', borderRadius: 10, height: 48, paddingHorizontal: 16, fontSize: 16, color: '#166534' },
  saveButton: { flexDirection: 'row', backgroundColor: '#16a34a', borderRadius: 10, height: 48, alignItems: 'center', justifyContent: 'center', gap: 8 },
  saveButtonText: { color: '#ffffff', fontWeight: '600', fontSize: 16 },
})

export default AddFoodScreen