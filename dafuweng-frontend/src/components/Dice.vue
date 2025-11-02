<template>
  <div class="dice-container">
    <div class="dice">
      <img :src="diceImage" alt="骰子" class="dice-image" />
    </div>
    
    <button 
      class="roll-button"
      @click="rollDice"
      :disabled="!isCurrentPlayerTurn || rolling"
    >
      {{ rolling ? '掷骰中...' : '掷骰子' }}
    </button>
    
    <div v-if="showResult" class="dice-result">
      <h3>结果: {{ diceResult }}</h3>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

// 从父组件接收的属性
const props = defineProps(['isCurrentPlayerTurn'])

// 掷骰子状态
const rolling = ref(false)
const showResult = ref(false)
const diceResult = ref(1)

// 骰子图片
const diceImage = ref('/images/dice/1.jpg')

// 掷骰子动画帧
const diceFrames = [
  '/images/dice/1.jpg',
  '/images/dice/2.jpg',
  '/images/dice/3.jpg',
  '/images/dice/4.jpg',
  '/images/dice/5.jpg',
  '/images/dice/6.jpg'
]

// 掷骰子
const rollDice = () => {
  if (!props.isCurrentPlayerTurn || rolling.value) {
    return
  }
  
  rolling.value = true
  showResult.value = false
  
  // 骰子动画
  let frameIndex = 0
  const animationInterval = setInterval(() => {
    frameIndex = (frameIndex + 1) % diceFrames.length
    diceImage.value = diceFrames[frameIndex]
  }, 100)
  
  // 模拟掷骰子结果
  setTimeout(() => {
    clearInterval(animationInterval)
    diceResult.value = Math.floor(Math.random() * 6) + 1
    diceImage.value = `/images/dice/${diceResult.value}.jpg`
    rolling.value = false
    showResult.value = true
    
    // 发送掷骰子结果给父组件
    emit('diceRolled', diceResult.value)
    
    // 3秒后隐藏结果
    setTimeout(() => {
      showResult.value = false
    }, 3000)
  }, 2000)
}

// 向父组件发送事件
const emit = defineEmits(['diceRolled'])
</script>

<style scoped>
.dice-container {
  position: absolute;
  bottom: 20px;
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  flex-direction: column;
  align-items: center;
  z-index: 100;
}

.dice {
  width: 100px;
  height: 100px;
  border-radius: 10px;
  overflow: hidden;
  margin-bottom: 15px;
  box-shadow: 0 0 10px rgba(0, 0, 0, 0.3);
}

.dice-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.roll-button {
  padding: 10px 20px;
  font-size: 18px;
  font-weight: bold;
  color: white;
  background-color: #4CAF50;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.roll-button:hover:not(:disabled) {
  background-color: #45a049;
}

.roll-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.dice-result {
  margin-top: 10px;
  padding: 10px 20px;
  background-color: rgba(255, 255, 255, 0.9);
  border-radius: 5px;
  box-shadow: 0 0 10px rgba(0, 0, 0, 0.3);
}

.dice-result h3 {
  margin: 0;
  font-size: 24px;
  color: #333;
}
</style>