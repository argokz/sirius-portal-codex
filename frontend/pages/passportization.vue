<template>
  <v-container class="section-spacing">
    <h1 class="text-h3 mb-4">Электронная паспортизация и ГИС</h1>
    <p class="mb-8">Цифровой паспорт сети: оборудование, камеры, арматура и объекты ПТС с привязкой к карте.</p>

    <v-row>
      <v-col cols="12" md="7">
        <v-img src="/images/main_func.png" rounded="xl" alt="ГИС ТГИД-07" />
      </v-col>
      <v-col cols="12" md="5">
        <v-list lines="three" density="comfortable">
          <v-list-item v-for="item in items" :key="item" :title="item" />
        </v-list>
        <v-btn color="primary" to="/demo" class="mt-4">Посмотреть пример паспорта</v-btn>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup lang="ts">
useSeo('Паспортизация и ГИС ТГИД-07', 'Интерактивная карта и паспортная база по объектам теплосети.', '/passportization')

const items = [
  'Интерактивная карта и геобаза объектов.',
  'Детальная карточка по трубам, узлам и оборудованию.',
  'Автоформирование паспортов магистральных и распределительных участков.',
  'Дополнительный учет объектов электроснабжения.'
]
</script>
