import { View, Text, SafeAreaView, ScrollView, StyleSheet, StatusBar } from 'react-native'
import React from 'react'
import { Bell } from 'lucide-react-native'

export function NotificationsScreen() {
  const notifications = [
    { id: '1', title: 'Meal Reminder', message: 'Time to log your lunch!', time: '2h ago' },
    { id: '2', title: 'Water Goal', message: 'You are 500ml away from your daily goal.', time: '5h ago' },
    { id: '3', title: 'New Diet Plan', message: 'Your trainer assigned a new diet plan.', time: '1d ago' },
  ]

  return (
    <SafeAreaView style={styles.container}>
      <StatusBar barStyle="dark-content" backgroundColor="#f0fdf4" />
      <ScrollView contentContainerStyle={styles.scrollContent}>
        <View style={styles.header}>
          <Text style={styles.title}>Notifications</Text>
          <Text style={styles.subtitle}>Stay updated with your schedule</Text>
        </View>

        <View style={styles.list}>
          {notifications.map(item => (
            <View key={item.id} style={styles.card}>
              <View style={styles.iconContainer}>
                <Bell size={20} color="#16a34a" />
              </View>
              <View style={styles.content}>
                <View style={styles.row}>
                  <Text style={styles.cardTitle}>{item.title}</Text>
                  <Text style={styles.time}>{item.time}</Text>
                </View>
                <Text style={styles.message}>{item.message}</Text>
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
  list: { gap: 12 },
  card: { flexDirection: 'row', backgroundColor: '#ffffff', borderRadius: 14, padding: 16, borderWidth: 1, borderColor: '#bbf7d0', gap: 14, alignItems: 'center' },
  iconContainer: { width: 44, height: 44, borderRadius: 22, backgroundColor: '#dcfce7', alignItems: 'center', justifyContent: 'center' },
  content: { flex: 1 },
  row: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', marginBottom: 4 },
  cardTitle: { fontSize: 15, fontWeight: '600', color: '#166534' },
  time: { fontSize: 11, color: '#94a3b8' },
  message: { fontSize: 13, color: '#15803d' },
})

export default NotificationsScreen