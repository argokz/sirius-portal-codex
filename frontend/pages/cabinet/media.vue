<template>
  <h1 class="text-h4 mb-4">Медиаматериалы</h1>
  <v-card rounded="xl">
    <v-card-text>
      <v-form @submit.prevent="create">
        <v-row>
          <v-col cols="12" md="3"><v-text-field v-model="form.name" label="Название" required /></v-col>
          <v-col cols="12" md="5"><v-text-field v-model="form.url" label="URL файла" required /></v-col>
          <v-col cols="12" md="2"><v-select v-model="form.media_type" :items="['image', 'video']" label="Тип" /></v-col>
          <v-col cols="12" md="2"><v-btn type="submit" color="primary" block>Добавить</v-btn></v-col>
        </v-row>
      </v-form>
      <v-divider class="my-4" />
      <v-table>
        <thead><tr><th>ID</th><th>Название</th><th>URL</th><th>Тип</th></tr></thead>
        <tbody><tr v-for="item in media" :key="item.id"><td>{{ item.id }}</td><td>{{ item.name }}</td><td>{{ item.url }}</td><td>{{ item.media_type }}</td></tr></tbody>
      </v-table>
    </v-card-text>
  </v-card>
</template>

<script setup lang="ts">
definePageMeta({ middleware: 'auth', layout: 'cabinet' })
const { api } = useApi()
const media = ref<any[]>([])
const form = reactive({ name: '', url: '', media_type: 'image', alt_text: '' })

const load = async () => {
  media.value = await api('/media')
}

const create = async () => {
  await api('/media', { method: 'POST', body: form })
  Object.assign(form, { name: '', url: '', media_type: 'image', alt_text: '' })
  await load()
}

await load()
</script>
