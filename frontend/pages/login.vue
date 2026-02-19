<template>
  <v-container class="section-spacing">
    <v-row justify="center">
      <v-col cols="12" md="5">
        <v-card rounded="xl">
          <v-card-title>Вход в CRM</v-card-title>
          <v-card-text>
            <v-form @submit.prevent="submit">
              <v-text-field v-model="email" label="E-mail" required />
              <v-text-field v-model="password" label="Пароль" required type="password" />
              <v-btn color="primary" type="submit" :loading="loading">Войти</v-btn>
            </v-form>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup lang="ts">
useSeo('CRM Вход', 'Авторизация сотрудников в личный кабинет Сириус.', '/login')
const { login } = useAuth()

const email = ref('admin@itwin.kz')
const password = ref('ChangeMe123!')
const loading = ref(false)

const submit = async () => {
  loading.value = true
  try {
    await login(email.value, password.value)
    await navigateTo('/cabinet')
  } finally {
    loading.value = false
  }
}
</script>
