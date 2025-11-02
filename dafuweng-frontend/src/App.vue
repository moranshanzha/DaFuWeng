<template>
  <div id="app">
    <GameMap />
    <PlayerStatus />
    <Backpack />
    <Dice />
    <EventModal v-if="showEventModal" :event="currentEvent" @close="showEventModal = false" />
  </div>
</template>

<script setup>
import { ref } from 'vue'
import GameMap from './components/GameMap.vue'
import PlayerStatus from './components/PlayerStatus.vue'
import Backpack from './components/Backpack.vue'
import Dice from './components/Dice.vue'
import EventModal from './components/EventModal.vue'

const showEventModal = ref(false)
const currentEvent = ref(null)

// 游戏状态管理
const gameStatus = ref(0) // 0: 未开始, 1: 选择人数, 2: 掷骰子, 3: 行走, 4: 事件, 5: 买地建房, 6: 结束
const currentPlayer = ref(0)
const players = ref([])
const mapStatus = ref([])
</script>

<style>
#app {
  width: 100vw;
  height: 100vh;
  position: relative;
  background-color: #f0f0f0;
}
</style>