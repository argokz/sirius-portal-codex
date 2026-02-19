<template>
  <v-container class="section-spacing">
    <h1 class="text-h3 mb-4">Контакты</h1>
    <v-row>
      <v-col cols="12" md="6">
        <v-card rounded="xl">
          <v-card-title>Напишите нам</v-card-title>
          <v-card-text>
            <v-form @submit.prevent="submit">
              <v-text-field v-model="form.name" label="Имя" required />
              <v-text-field v-model="form.email" label="E-mail" required type="email" />
              <v-text-field v-model="form.phone" label="Телефон" />
              <v-textarea v-model="form.message" label="Сообщение" required />
              <v-btn type="submit" color="primary" :loading="loading">Отправить</v-btn>
            </v-form>
          </v-card-text>
        </v-card>
      </v-col>
      <v-col cols="12" md="6">
        <v-card rounded="xl" class="h-100">
          <v-card-title>Быстрые каналы связи</v-card-title>
          <v-card-text>
            <p>E-mail: <a href="mailto:info@itwin.kz">info@itwin.kz</a></p>
            <p>WhatsApp: <a href="https://wa.me/77000000000" target="_blank" rel="noopener">+7 700 000 00 00</a></p>
            <p>Домен: itwin.kz</p>
          </v-card-text>
        </v-card>
      </v-col>
    </v-row>
    <v-snackbar v-model="snack" color="success">Сообщение отправлено</v-snackbar>
  </v-container>
</template>

<script setup lang="ts">
useSeo('Контакты Сириус ТГИД-07', 'Свяжитесь с нами по почте, WhatsApp или через форму на сайте.', '/contacts')

const { api } = useApi()
const loading = ref(false)
const snack = ref(false)
const form = reactive({ name: '', email: '', phone: '', message: '' })

const submit = async () => {
  loading.value = true
  try {
    await api('/public/contact', {
      method: 'POST',
      body: { ...form, source: 'contacts-page' }
    })
    form.name = ''
    form.email = ''
    form.phone = ''
    form.message = ''
    snack.value = true
  } finally {
    loading.value = false
  }
}
</script>
