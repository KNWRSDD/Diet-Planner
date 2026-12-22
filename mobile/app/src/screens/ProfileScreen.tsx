import { View, Text, SafeAreaView, StyleSheet, StatusBar, TouchableOpacity } from 'react-native'
import React from 'react'
import { useDispatch, useSelector } from 'react-redux'
import { RootState } from '@/store/index'
import { logoutUser } from '@/store/slices/authSlice'
import { User, Mail, LogOut, ShieldCheck } from 'lucide-react-native'

export function ProfileScreen() {
  const dispatch = useDispatch()
  const { user } = useSelector((state: RootState) => state.auth)

  return (
    <SafeAreaView style={styles.container}>
      <StatusBar barStyle="dark-content" backgroundColor="#f0fdf4" />
      <View style={styles.content}>
        <View style={styles.avatar}>
          <User size={40} color="#ffffff" />
        </View>
        <Text style={styles.name}>{user?.first_name ? `${user.first_name}${user.last_name ? ' ' + user.last_name : ''}` : user?.username || 'User'}</Text>
        <Text style={styles.email}>{user?.email}</Text>

        <View style={styles.infoCard}>
          <View style={styles.infoRow}>
            <Mail size={18} color="#15803d" />
            <Text style={styles.infoText}>{user?.email}</Text>
          </View>
          <View style={styles.infoRow}>
            <ShieldCheck size={18} color="#15803d" />
            <Text style={styles.infoText}>{user?.role?.toUpperCase()}</Text>
          </View>
        </View>

        <TouchableOpacity
          style={styles.logoutButton}
          onPress={() => dispatch(logoutUser() as any)}
        >
          <LogOut size={20} color="#ffffff" />
          <Text style={styles.logoutText}>Sign Out</Text>
        </TouchableOpacity>
      </View>
    </SafeAreaView>
  )
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#f0fdf4', justifyContent: 'center', padding: 20 },
  content: { alignItems: 'center' },
  avatar: { width: 100, height: 100, borderRadius: 50, backgroundColor: '#16a34a', alignItems: 'center', justifyContent: 'center', marginBottom: 20 },
  name: { fontSize: 24, fontWeight: '700', color: '#166534', marginBottom: 4 },
  email: { fontSize: 14, color: '#15803d', marginBottom: 24 },
  infoCard: { width: '100%', backgroundColor: '#ffffff', borderRadius: 16, padding: 20, borderWidth: 1, borderColor: '#bbf7d0', gap: 16, marginBottom: 24 },
  infoRow: { flexDirection: 'row', alignItems: 'center', gap: 12 },
  infoText: { fontSize: 15, color: '#166534' },
  logoutButton: { flexDirection: 'row', backgroundColor: '#dc2626', paddingVertical: 14, paddingHorizontal: 24, borderRadius: 12, alignItems: 'center', gap: 8 },
  logoutText: { color: '#ffffff', fontWeight: '600', fontSize: 16 },
})

export default ProfileScreen