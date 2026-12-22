import * as React from 'react'
import { StatusBar, View, Text, StyleSheet } from 'react-native'
import { NavigationContainer } from '@react-navigation/native'
import { createNativeStackNavigator } from '@react-navigation/native-stack'
import { createDrawerNavigator } from '@react-navigation/drawer'
import { Provider, useSelector } from 'react-redux'
import { store } from '@/store/store'
import { SafeAreaProvider } from 'react-native-safe-area-context'
import { RootState } from '@/store/index'

import { LoginScreen } from '@/screens/auth/LoginScreen'
import { RegisterScreen } from '@/screens/auth/RegisterScreen'
import { DashboardScreen } from '@/screens/dashboard/DashboardScreen'
import { ProfileScreen } from '@/screens/ProfileScreen'
import { WaterScreen } from '@/screens/WaterScreen'
import { WeightScreen } from '@/screens/WeightScreen'
import { FoodLogScreen } from '@/screens/FoodLogScreen'
import { AddFoodScreen } from '@/screens/AddFoodScreen'
import { DietPlanScreen } from '@/screens/DietPlanScreen'
import { NotificationsScreen } from '@/screens/NotificationsScreen'
import { DrawerContent } from '@/components/navigation/DrawerContent'

const Stack = createNativeStackNavigator()
const Drawer = createDrawerNavigator()

const PlaceholderScreen = ({ route }: any) => (
  <View style={styles.placeholderContainer}>
    <Text style={styles.placeholderText}>{route.name} Screen</Text>
    <Text style={styles.placeholderSubtext}>Coming Soon</Text>
  </View>
)

const DrawerNavigator = () => {
  const { user } = useSelector((state: RootState) => state.auth)

  return (
    <Drawer.Navigator
      drawerContent={(props) => <DrawerContent {...props} />}
      screenOptions={{ drawerType: 'front', drawerStyle: { width: 280 } }}
    >
      <Drawer.Screen name="Dashboard" component={DashboardScreen} />
      <Drawer.Screen name="Profile" component={ProfileScreen} />
      <Drawer.Screen name="Nutrition" component={PlaceholderScreen} />
      <Drawer.Screen name="Foods" component={AddFoodScreen} />
      <Drawer.Screen name="Diet" component={DietPlanScreen} />
      <Drawer.Screen name="Meals" component={FoodLogScreen} />
      <Drawer.Screen name="Water" component={WaterScreen} />
      <Drawer.Screen name="Weight" component={WeightScreen} />
      <Drawer.Screen name="Recipes" component={PlaceholderScreen} />
      <Drawer.Screen name="Groceries" component={PlaceholderScreen} />
      <Drawer.Screen name="Notifications" component={NotificationsScreen} />
      {user?.role === 'admin' && (
        <Drawer.Screen name="Admin" component={PlaceholderScreen} />
      )}
    </Drawer.Navigator>
  )
}

const StackNavigator = () => {
  const { isAuthenticated } = useSelector((state: RootState) => state.auth)

  return (
    <Stack.Navigator screenOptions={{ headerShown: false }}>
      {isAuthenticated ? (
        <>
          <Stack.Screen name="Main" component={DrawerNavigator} />
          <Stack.Screen name="AddFood" component={AddFoodScreen} />
        </>
      ) : (
        <>
          <Stack.Screen name="Login" component={LoginScreen} />
          <Stack.Screen name="Register" component={RegisterScreen} />
        </>
      )}
    </Stack.Navigator>
  )
}

export default function App() {
  return (
    <Provider store={store}>
      <SafeAreaProvider>
        <StatusBar barStyle="dark-content" backgroundColor="#ffffff" />
        <NavigationContainer>
          <StackNavigator />
        </NavigationContainer>
      </SafeAreaProvider>
    </Provider>
  )
}

const styles = StyleSheet.create({
  placeholderContainer: { flex: 1, backgroundColor: '#f0fdf4', justifyContent: 'center', alignItems: 'center' },
  placeholderText: { fontSize: 20, fontWeight: '700', color: '#166534' },
  placeholderSubtext: { fontSize: 14, color: '#15803d', marginTop: 4 },
})
