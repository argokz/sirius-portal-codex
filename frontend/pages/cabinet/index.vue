<template>
  <h1 class="text-h4 mb-4">Панель сотрудника</h1>
  <v-row>
    <v-col cols="12" md="4" v-for="item in cards" :key="item.title">
      <v-card rounded="xl" class="h-100">
        <v-card-title>{{ item.title }}</v-card-title>
        <v-card-text>{{ item.body }}</v-card-text>
        <v-card-actions><v-btn color="primary" :to="item.link">Открыть</v-btn></v-card-actions>
      </v-card>
    </v-col>
  </v-row>
</template>

<script setup lang="ts">
definePageMeta({ middleware: 'auth', layout: 'cabinet' })

const cards = [
  { title: 'Контент сайта', body: 'Изменение заголовков, блоков текста и CTA.', link: '/cabinet/content' },
  { title: 'Медиаматериалы', body: 'Управление ссылками на изображения и видео.', link: '/cabinet/media' },
  { title: 'Заявки клиентов', body: 'Просмотр и статус обработки демо-заявок.', link: '/cabinet/leads' }
]
</script>
