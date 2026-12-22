import { View, Text, SafeAreaView, ScrollView, TouchableOpacity, TextInput, StyleSheet, ActivityIndicator, StatusBar } from 'react-native'
import React, { useState } from 'react'
import { useNavigation } from '@react-navigation/native'
import { useDispatch, useSelector } from 'react-redux'
import { RootState } from '@/store/index'
import { registerUser } from '@/store/slices/authSlice'
import { registerSchema, RegisterFormData } from '@/utils/validation'
import { Mail, Lock, User as UserIcon, AlertCircle } from 'lucide-react-native'

export function RegisterScreen() {
  const navigation = useNavigation<any>()
  const dispatch = useDispatch()
  const { isLoading, error } = useSelector((state: RootState) => state.auth)

  const [username, setUsername] = useState('')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [confirmPassword, setConfirmPassword] = useState('')
  const [role, setRole] = useState<'user' | 'trainer'>('user')

  const onRegister = () => {
    const result = registerSchema.safeParse({ username, email, password, confirm_password: confirmPassword, first_name: '', last_name: '' })
    if (!result.success) return
    dispatch(registerUser(result.data as RegisterFormData) as any)
  }

  return (
    <SafeAreaView style={styles.container}>
      <StatusBar barStyle="dark-content" backgroundColor="#f0fdf4" />
      <ScrollView contentContainerStyle={styles.scrollContent}>
        <View style={styles.header}>
          <View style={styles.logoContainer}>
            <View style={styles.logoBg} />
          </View>
          <Text style={styles.title}>Create Account</Text>
          <Text style={styles.subtitle}>Join Diet Planner to start your journey</Text>
        </View>

        {error && (
          <View style={styles.errorContainer}>
            <AlertCircle size={16} color="#dc2626" style={styles.errorIcon} />
            <Text style={styles.errorText}>{error}</Text>
          </View>
        )}

        <View style={styles.form}>
          <View style={styles.inputGroup}>
            <UserIcon size={20} color="#94a3b8" style={styles.inputIcon} />
            <TextInput
              placeholder="Username"
              placeholderTextColor="#94a3b8"
              value={username}
              onChangeText={setUsername}
              autoCapitalize="none"
              style={styles.input}
            />
          </View>

          <View style={styles.inputGroup}>
            <Mail size={20} color="#94a3b8" style={styles.inputIcon} />
            <TextInput
              placeholder="Email address"
              placeholderTextColor="#94a3b8"
              value={email}
              onChangeText={setEmail}
              autoCapitalize="none"
              keyboardType="email-address"
              style={styles.input}
            />
          </View>

          <View style={styles.inputGroup}>
            <Lock size={20} color="#94a3b8" style={styles.inputIcon} />
            <TextInput
              placeholder="Password"
              placeholderTextColor="#94a3b8"
              value={password}
              onChangeText={setPassword}
              secureTextEntry
              style={styles.input}
            />
          </View>

          <View style={styles.inputGroup}>
            <Lock size={20} color="#94a3b8" style={styles.inputIcon} />
            <TextInput
              placeholder="Confirm Password"
              placeholderTextColor="#94a3b8"
              value={confirmPassword}
              onChangeText={setConfirmPassword}
              secureTextEntry
              style={styles.input}
            />
          </View>

          <View style={styles.roleContainer}>
            <Text style={styles.roleLabel}>I am a:</Text>
            <View style={styles.roleButtons}>
              <TouchableOpacity
                style={[styles.roleButton, role === 'user' && styles.roleButtonActive]}
                onPress={() => setRole('user')}
              >
                <Text style={[styles.roleButtonText, role === 'user' && styles.roleButtonTextActive]}>User</Text>
              </TouchableOpacity>
              <TouchableOpacity
                style={[styles.roleButton, role === 'trainer' && styles.roleButtonActive]}
                onPress={() => setRole('trainer')}
              >
                <Text style={[styles.roleButtonText, role === 'trainer' && styles.roleButtonTextActive]}>Trainer</Text>
              </TouchableOpacity>
            </View>
          </View>
        </View>

        <TouchableOpacity
          style={[styles.button, isLoading && styles.buttonDisabled]}
          onPress={onRegister}
          disabled={isLoading}
        >
          {isLoading ? (
            <ActivityIndicator size="small" color="white" />
          ) : (
            <Text style={styles.buttonText}>Create account</Text>
          )}
        </TouchableOpacity>

        <View style={styles.footer}>
          <Text style={styles.footerText}>Already have an account?</Text>
          <TouchableOpacity onPress={() => navigation.navigate('Login')} style={styles.linkContainer}>
            <Text style={styles.linkText}>Sign in</Text>
          </TouchableOpacity>
        </View>
      </ScrollView>
    </SafeAreaView>
  )
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#f0fdf4' },
  scrollContent: { flexGrow: 1, padding: 24, justifyContent: 'center' },
  header: { alignItems: 'center', marginBottom: 24 },
  logoContainer: { width: 64, height: 64, borderRadius: 32, backgroundColor: '#dcfce7', alignItems: 'center', justifyContent: 'center', marginBottom: 16 },
  logoBg: { width: 32, height: 32, backgroundColor: '#16a34a', borderRadius: 16 },
  title: { fontSize: 24, fontWeight: '700', color: '#166534', marginBottom: 8 },
  subtitle: { fontSize: 14, color: '#15803d', textAlign: 'center' },
  errorContainer: { flexDirection: 'row', alignItems: 'center', backgroundColor: '#fef2f2', padding: 12, borderRadius: 8, marginBottom: 20 },
  errorIcon: { marginRight: 8 },
  errorText: { fontSize: 13, color: '#dc2626', flex: 1 },
  form: { gap: 16, marginBottom: 16 },
  inputGroup: { flexDirection: 'row', alignItems: 'center', backgroundColor: '#ffffff', borderWidth: 1, borderColor: '#bbf7d0', borderRadius: 10, paddingHorizontal: 12 },
  inputIcon: { marginRight: 8 },
  input: { flex: 1, height: 48, fontSize: 15, color: '#166534' },
  roleContainer: { marginTop: 4 },
  roleLabel: { fontSize: 14, fontWeight: '600', color: '#166534', marginBottom: 8 },
  roleButtons: { flexDirection: 'row', gap: 12 },
  roleButton: { flex: 1, height: 44, borderWidth: 1, borderColor: '#bbf7d0', borderRadius: 10, alignItems: 'center', justifyContent: 'center', backgroundColor: '#ffffff' },
  roleButtonActive: { backgroundColor: '#16a34a', borderColor: '#16a34a' },
  roleButtonText: { fontSize: 14, fontWeight: '600', color: '#15803d' },
  roleButtonTextActive: { color: '#ffffff' },
  button: { backgroundColor: '#16a34a', borderRadius: 10, height: 48, alignItems: 'center', justifyContent: 'center', marginTop: 8 },
  buttonDisabled: { opacity: 0.6 },
  buttonText: { fontSize: 16, fontWeight: '600', color: '#ffffff' },
  footer: { alignItems: 'center', marginTop: 24 },
  footerText: { fontSize: 14, color: '#15803d' },
  linkContainer: { marginTop: 4 },
  linkText: { fontSize: 14, fontWeight: '600', color: '#16a34a' },
})

export default RegisterScreen