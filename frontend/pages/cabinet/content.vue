<template>
  <h1 class="text-h4 mb-4">Управление контентом</h1>
  <v-card rounded="xl">
    <v-card-text>
      <v-table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Страница</th>
            <th>Ключ</th>
            <th>Заголовок</th>
            <th>Действия</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="item in content" :key="item.id">
            <td>{{ item.id }}</td>
            <td>{{ item.page_slug }}</td>
            <td>{{ item.key }}</td>
            <td>{{ item.title }}</td>
            <td><v-btn size="small" color="primary" @click="pick(item)">Редактировать</v-btn></td>
          </tr>
        </tbody>
      </v-table>
    </v-card-text>
  </v-card>

  <v-card rounded="xl" class="mt-6" v-if="selected">
    <v-card-title>Редактирование #{{ selected.id }}</v-card-title>
    <v-card-text>
      <v-text-field v-model="selected.title" label="Заголовок" />
      <v-textarea v-model="selected.body" label="Текст" rows="6" />
      <v-text-field v-model="selected.cta_text" label="Текст кнопки" />
      <v-text-field v-model="selected.cta_link" label="Ссылка кнопки" />
      <v-btn color="secondary" :loading="loading" @click="save">Сохранить</v-btn>
    </v-card-text>
  </v-card>
</template>

<script setup lang="ts">
import type { ContentBlock } from '~/types'

definePageMeta({ middleware: 'auth', layout: 'cabinet' })
const { api } = useApi()
const content = ref<ContentBlock[]>([])
const selected = ref<ContentBlock | null>(null)
const loading = ref(false)

const load = async () => {
  content.value = await api('/content')
}

const pick = (item: ContentBlock) => {
  selected.value = { ...item }
}

const save = async () => {
  if (!selected.value) {
    return
  }
  loading.value = true
  try {
    await api(`/content/${selected.value.id}`, { method: 'PUT', body: selected.value })
    await load()
  } finally {
    loading.value = false
  }
}

await load()
</script>
