export default defineNuxtRouteMiddleware(async (to) => {
  if (!to.path.startsWith('/cabinet')) {
    return
  }

  const { token, fetchMe, user } = useAuth()

  if (!token.value) {
    return navigateTo('/login')
  }

  if (!user.value) {
    await fetchMe()
  }

  if (!user.value) {
    return navigateTo('/login')
  }
})
