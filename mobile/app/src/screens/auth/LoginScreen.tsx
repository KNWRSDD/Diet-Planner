import { View, Text, SafeAreaView, ScrollView, TouchableOpacity, TextInput, StyleSheet, ActivityIndicator, StatusBar } from 'react-native'
import React, { useState } from 'react'
import { useNavigation } from '@react-navigation/native'
import { useDispatch, useSelector } from 'react-redux'
import { RootState } from '@/store/index'
import { loginUser } from '@/store/slices/authSlice'
import { loginSchema, LoginFormData } from '@/utils/validation'
import { Mail, Lock, AlertCircle } from 'lucide-react-native'

export function LoginScreen() {
  const navigation = useNavigation<any>()
  const dispatch = useDispatch()
  const { isLoading, error } = useSelector((state: RootState) => state.auth)

  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')

  const onLogin = () => {
    const result = loginSchema.safeParse({ email, password })
    if (!result.success) return
    dispatch(loginUser(result.data as LoginFormData) as any)
  }

  return (
    <SafeAreaView style={styles.container}>
      <StatusBar barStyle="dark-content" backgroundColor="#f0fdf4" />
      <ScrollView contentContainerStyle={styles.scrollContent}>
        <View style={styles.header}>
          <View style={styles.logoContainer}>
            <View style={styles.logoBg} />
          </View>
          <Text style={styles.title}>Welcome back</Text>
          <Text style={styles.subtitle}>Sign in to your Diet Planner account</Text>
        </View>

        {error && (
          <View style={styles.errorContainer}>
            <AlertCircle size={16} color="#dc2626" style={styles.errorIcon} />
            <Text style={styles.errorText}>{error}</Text>
          </View>
        )}

        <View style={styles.form}>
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
        </View>

        <TouchableOpacity
          style={[styles.button, isLoading && styles.buttonDisabled]}
          onPress={onLogin}
          disabled={isLoading}
        >
          {isLoading ? (
            <ActivityIndicator size="small" color="white" />
          ) : (
            <Text style={styles.buttonText}>Sign in</Text>
          )}
        </TouchableOpacity>

        <View style={styles.footer}>
          <Text style={styles.footerText}>Don't have an account?</Text>
          <TouchableOpacity onPress={() => navigation.navigate('Register')} style={styles.linkContainer}>
            <Text style={styles.linkText}>Create an account</Text>
          </TouchableOpacity>
        </View>
      </ScrollView>
    </SafeAreaView>
  )
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#f0fdf4' },
  scrollContent: { flexGrow: 1, padding: 24, justifyContent: 'center' },
  header: { alignItems: 'center', marginBottom: 32 },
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
  button: { backgroundColor: '#16a34a', borderRadius: 10, height: 48, alignItems: 'center', justifyContent: 'center', marginTop: 8 },
  buttonDisabled: { opacity: 0.6 },
  buttonText: { fontSize: 16, fontWeight: '600', color: '#ffffff' },
  footer: { alignItems: 'center', marginTop: 24 },
  footerText: { fontSize: 14, color: '#15803d' },
  linkContainer: { marginTop: 4 },
  linkText: { fontSize: 14, fontWeight: '600', color: '#16a34a' },
})

export default LoginScreen