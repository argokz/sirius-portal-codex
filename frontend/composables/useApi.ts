export const useApi = () => {
  const config = useRuntimeConfig()
  const token = useCookie<string | null>('sirius_token', { sameSite: 'lax' })

  const api = $fetch.create({
    baseURL: config.public.apiBase,
    onRequest({ options }) {
      if (token.value) {
        options.headers = {
          ...(options.headers || {}),
          Authorization: `Bearer ${token.value}`
        }
      }
    }
  })

  return { api, token }
}
