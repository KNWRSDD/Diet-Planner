import * as React from 'react'
import { View, Text, TouchableOpacity, ScrollView, SafeAreaView, StyleSheet } from 'react-native'
import { useNavigation } from '@react-navigation/native'
import { useDispatch, useSelector } from 'react-redux'
import { RootState } from '@/store/index'
import { logoutUser } from '@/store/slices/authSlice'
import { LogOut, Home, User, HeartPulse, Plate, Droplets, Scale, BookOpen, ClipboardList, Bell, ShieldCheck } from 'lucide-react-native'

const DrawerContent = (props: any) => {
  const { user } = useSelector((state: RootState) => state.auth)
  const dispatch = useDispatch<any>()
  const navigation = useNavigation()

  const menuItems = [
    { name: 'Dashboard', icon: Home, screen: 'Dashboard' },
    { name: 'Profile', icon: User, screen: 'Profile' },
    { name: 'Nutrition', icon: HeartPulse, screen: 'Nutrition' },
    { name: 'Foods', icon: Plate, screen: 'Foods' },
    { name: 'Diet Plan', icon: ClipboardList, screen: 'Diet' },
    { name: 'Meals', icon: Plate, screen: 'Meals' },
    { name: 'Water', icon: Droplets, screen: 'Water' },
    { name: 'Weight', icon: Scale, screen: 'Weight' },
    { name: 'Recipes', icon: BookOpen, screen: 'Recipes' },
    { name: 'Groceries', icon: ClipboardList, screen: 'Groceries' },
    { name: 'Notifications', icon: Bell, screen: 'Notifications' },
  ]

  return (
    <SafeAreaView style={styles.container} edges={['left']}>
      <ScrollView contentContainerStyle={styles.scrollContent}>
        <View style={styles.header}>
          <View style={styles.avatar}>
            <View style={styles.avatarBg} />
          </View>
          <Text style={styles.userName}>{user?.username || 'User'}</Text>
          <Text style={styles.userEmail}>{user?.email || ''}</Text>
          <Text style={styles.userRole}>{user?.role || 'user'}</Text>
        </View>

        <View style={styles.section}>
          {menuItems.map((item) => (
            <TouchableOpacity
              key={item.name}
              style={styles.menuItem}
              onPress={() => {
                navigation.navigate(item.screen)
                navigation.closeDrawer()
              }}
            >
              <item.icon style={styles.menuIcon} />
              <Text style={styles.menuLabel}>{item.name}</Text>
            </TouchableOpacity>
          ))}
        </View>

        <View style={styles.section}>
          {user?.role === 'admin' && (
            <TouchableOpacity
              style={styles.menuItem}
              onPress={() => {
                navigation.navigate('Admin')
                navigation.closeDrawer()
              }}
            >
              <ShieldCheck style={styles.menuIcon} />
              <Text style={styles.menuLabel}>Admin</Text>
            </TouchableOpacity>
          )}
          <TouchableOpacity
            style={[styles.menuItem, styles.logoutItem]}
            onPress={() => {
              dispatch(logoutUser())
              navigation.closeDrawer()
            }}
          >
            <LogOut style={styles.menuIcon} />
            <Text style={styles.menuLabel}>Sign Out</Text>
          </TouchableOpacity>
        </View>
      </ScrollView>
    </SafeAreaView>
  )
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#f8fafc' },
  scrollContent: { paddingBottom: 40 },
  header: { padding: 20, borderBottomWidth: 1, borderBottomColor: '#e2e8f0', marginBottom: 16 },
  avatar: { width: 60, height: 60, borderRadius: 30, backgroundColor: '#e2e8f0', alignItems: 'center', justifyContent: 'center', marginBottom: 12 },
  avatarBg: { width: 32, height: 32, backgroundColor: '#3b82f6', borderRadius: 16 },
  userName: { fontSize: 18, fontWeight: '700', color: '#1e293b', textAlign: 'center' },
  userEmail: { fontSize: 12, color: '#64748b', textAlign: 'center', marginTop: 2 },
  userRole: { fontSize: 10, fontWeight: '600', color: '#3b82f6', textAlign: 'center', marginTop: 4, textTransform: 'uppercase' },
  section: { paddingHorizontal: 16 },
  menuItem: { flexDirection: 'row', alignItems: 'center', paddingVertical: 12, paddingHorizontal: 16, borderRadius: 12 },
  logoutItem: { marginTop: 8, backgroundColor: '#fef2f2' },
  menuIcon: { width: 24, height: 24, marginRight: 12, color: '#64748b' },
  menuLabel: { fontSize: 15, color: '#1e293b', fontWeight: '500' },
})

export default DrawerContent
