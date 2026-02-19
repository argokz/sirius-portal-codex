<template>
  <v-container class="section-spacing">
    <h1 class="text-h3 mb-4">{{ title }}</h1>
    <p class="mb-8">{{ intro }}</p>
    <v-row>
      <v-col cols="12" md="6" v-for="feature in features" :key="feature.title">
        <v-card rounded="xl" class="feature-card h-100">
          <v-card-title>{{ feature.title }}</v-card-title>
          <v-card-text>{{ feature.body }}</v-card-text>
        </v-card>
      </v-col>
    </v-row>
    <div class="mt-6 d-flex ga-3">
      <v-btn color="secondary" to="/demo">Заказать расчет модели</v-btn>
      <v-btn variant="text" color="primary" to="/operations">Связь с ремонтами</v-btn>
    </div>
  </v-container>
</template>

<script setup lang="ts">
useSeo('Моделирование и расчеты ТГИД-07', 'Теплогидравлические режимы, пьезометрические графики и расчет потерь.', '/modeling')

const { byKey } = await usePageContent('modeling')
const planning = computed(() => byKey('planning'))
const title = computed(() => planning.value?.title || 'Высокоточные теплогидравлические расчеты')
const intro = computed(() => planning.value?.body || 'Сердце ТГИД-07 — модуль создания математической модели сети с анализом режимов, графиков и потерь.')

const features = [
  { title: 'Плановый и фактический режимы', body: 'Подбор дроссельных устройств и анализ состояния сети на текущих данных.' },
  { title: 'Летний режим и ГВС', body: 'Алгоритмы межотопительного периода с оптимизацией насосных станций.' },
  { title: 'Пьезометрические графики', body: 'Автоматическое построение графиков давления для поиска рисков и узких мест.' },
  { title: 'Тепловые потери', body: 'Нормативные и фактические потери по типам прокладки и состоянию изоляции.' }
]
</script>
