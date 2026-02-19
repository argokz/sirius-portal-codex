<template>
  <v-container class="section-spacing">
    <h1 class="text-h3 mb-4">Web-версия ТГИД-07</h1>
    <p class="mb-8">Доступ к расчетам и схеме теплосети из браузера на ПК, планшете и смартфоне.</p>

    <v-row>
      <v-col cols="12" md="4" v-for="item in capabilities" :key="item.title">
        <v-card class="feature-card" rounded="xl" height="100%">
          <v-card-title>{{ item.title }}</v-card-title>
          <v-card-text>{{ item.body }}</v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <v-btn class="mt-6" color="primary" to="/demo">Запросить демо-доступ</v-btn>
  </v-container>
</template>

<script setup lang="ts">
useSeo('Web-версия ТГИД-07', 'Удаленный доступ к структуре сети, расчетам и графикам.', '/web-version')

const capabilities = [
  { title: 'Работа в браузере', body: 'Chrome, Safari и другие браузеры без установки тяжелого ПО.' },
  { title: 'Поиск и навигация', body: 'Быстрый поиск абонентов, камер и участков прямо на выезде.' },
  { title: 'Безопасность', body: 'Ролевой доступ, SSL и разграничение операций чтения/редактирования.' }
]
</script>
