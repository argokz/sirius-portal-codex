<template>
  <v-container class="section-spacing">
    <h1 class="text-h3 mb-4">Заявка на демо-версию</h1>
    <v-card rounded="xl" max-width="800">
      <v-card-text>
        <v-form @submit.prevent="submitDemo">
          <v-row>
            <v-col cols="12" md="6"><v-text-field v-model="form.name" label="Имя" required /></v-col>
            <v-col cols="12" md="6"><v-text-field v-model="form.company" label="Компания" /></v-col>
            <v-col cols="12" md="6"><v-text-field v-model="form.email" label="E-mail" required type="email" /></v-col>
            <v-col cols="12" md="6"><v-text-field v-model="form.phone" label="Телефон" /></v-col>
            <v-col cols="12"><v-textarea v-model="form.message" label="Что хотите посмотреть в демо" required /></v-col>
          </v-row>
          <v-btn type="submit" color="secondary" :loading="loading">Отправить заявку</v-btn>
        </v-form>
      </v-card-text>
    </v-card>
    <v-snackbar v-model="snack" color="success">Заявка отправлена</v-snackbar>
  </v-container>
</template>

<script setup lang="ts">
useSeo('Демо ТГИД-07', 'Оставьте заявку на демонстрацию ТГИД-07 для вашей компании.', '/demo')

const { api } = useApi()
const loading = ref(false)
const snack = ref(false)
const form = reactive({ name: '', company: '', email: '', phone: '', message: '' })

const submitDemo = async () => {
  loading.value = true
  try {
    await api('/public/demo-requests', { method: 'POST', body: { ...form, source: 'demo-page' } })
    Object.assign(form, { name: '', company: '', email: '', phone: '', message: '' })
    snack.value = true
  } finally {
    loading.value = false
  }
}
</script>
