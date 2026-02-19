<template>
  <v-container class="section-spacing">
    <h1 class="text-h3 mb-4">{{ title }}</h1>
    <p class="mb-8">{{ intro }}</p>

    <v-row>
      <v-col cols="12" md="6" v-for="feature in modules" :key="feature.title">
        <v-card rounded="xl" class="feature-card h-100">
          <v-card-title>{{ feature.title }}</v-card-title>
          <v-card-text>{{ feature.body }}</v-card-text>
        </v-card>
      </v-col>
    </v-row>

    <v-btn class="mt-6" color="secondary" to="/modeling">Перейти к моделированию</v-btn>
  </v-container>
</template>

<script setup lang="ts">
useSeo('Эксплуатация и ремонт ТГИД-07', 'Учет дефектов, опрессовки, ТОиР и коррозии в едином контуре.', '/operations')

const { byKey } = await usePageContent('operations')
const maintenance = computed(() => byKey('maintenance'))
const title = computed(() => maintenance.value?.title || 'Эксплуатация и ремонты')
const intro = computed(() => maintenance.value?.body || 'АРМ для управления надежностью: дефекты, опрессовка, ТОиР и мониторинг коррозии.')

const modules = [
  { title: 'Учет нарушений', body: 'Фиксация инцидентов на карте, классификация и аналитика аварийности.' },
  { title: 'Опрессовка', body: 'Контуры испытаний, фиксация повреждений и автоматические акты.' },
  { title: 'ТОиР', body: 'Планирование работ, статусы выполнения и управленческая отчетность.' },
  { title: 'Коррозия', body: 'Анализ скорости износа и рекомендации по приоритезации замен.' }
]
</script>
