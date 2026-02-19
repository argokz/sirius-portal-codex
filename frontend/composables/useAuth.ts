import type { User } from '~/types'

export const useAuth = () => {
  const { api, token } = useApi()
  const user = useState<User | null>('auth_user', () => null)

  const login = async (email: string, password: string) => {
    const response = await api<{ access_token: string }>('/auth/login', {
      method: 'POST',
      body: { email, password }
    })
    token.value = response.access_token
    await fetchMe()
  }

  const fetchMe = async () => {
    if (!token.value) {
      user.value = null
      return
    }

    user.value = await api<User>('/auth/me')
  }

  const logout = () => {
    token.value = null
    user.value = null
    navigateTo('/login')
  }

  return { user, login, fetchMe, logout, token }
}
