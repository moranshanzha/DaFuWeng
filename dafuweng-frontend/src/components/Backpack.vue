<template>
  <div class="backpack">
    <h2>背包</h2>
    
    <div class="backpack-header">
      <div class="player-info">
        <img :src="currentPlayer.role.avatarUrl" alt="玩家头像" class="player-avatar" />
        <span class="player-name">{{ currentPlayer.name }}</span>
      </div>
      
      <div class="money-info">
        <span class="money-label">金钱:</span>
        <span class="money-value">￥{{ currentPlayer.money }}</span>
      </div>
    </div>
    
    <div class="item-grid">
      <div 
        v-for="item in backpackItems" 
        :key="item.id"
        class="item-slot"
        @click="selectItem(item)"
        :class="{ 'selected': selectedItem?.id === item.id }"
      >
        <img :src="item.item.iconUrl" alt="道具图标" class="item-icon" />
        <div class="item-count">{{ item.quantity }}</div>
        <div class="item-name">{{ item.item.displayName }}</div>
      </div>
      
      <!-- 空槽位 -->
      <div 
        v-for="i in (maxSlots - backpackItems.length)" 
        :key="`empty-${i}`"
        class="item-slot empty"
      >
        <img src="/images/items/empty_slot.png" alt="空槽位" class="item-icon" />
      </div>
    </div>
    
    <div v-if="selectedItem" class="item-details">
      <h3>{{ selectedItem.item.displayName }}</h3>
      <p class="item-description">{{ selectedItem.item.description }}</p>
      
      <div class="item-properties">
        <div class="property-item">
          <span class="property-label">类型:</span>
          <span class="property-value">{{ formatItemType(selectedItem.item.type) }}</span>
        </div>
        
        <div class="property-item">
          <span class="property-label">效果:</span>
          <span class="property-value">{{ selectedItem.item.effectValue }} {{ getEffectTarget(selectedItem.item.effectTarget) }}</span>
        </div>
        
        <div class="property-item">
          <span class="property-label">持续时间:</span>
          <span class="property-value">{{ formatDuration(selectedItem.item.effectDuration) }}</span>
        </div>
        
        <div class="property-item">
          <span class="property-label">价格:</span>
          <span class="property-value">￥{{ selectedItem.item.price }}</span>
        </div>
      </div>
      
      <div class="item-actions">
        <button 
          class="use-button"
          @click="useItem(selectedItem)"
          :disabled="!isCurrentPlayerTurn"
        >
          使用
        </button>
        
        <button 
          class="drop-button"
          @click="dropItem(selectedItem)"
          :disabled="!isCurrentPlayerTurn"
        >
          丢弃
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'

// 从父组件接收的属性
const props = defineProps(['currentPlayer', 'backpackItems', 'isCurrentPlayerTurn'])

// 选中的道具
const selectedItem = ref(null)

// 最大槽位数量
const maxSlots = 20

// 选择道具
const selectItem = (item) => {
  selectedItem.value = item
}

// 使用道具
const useItem = (item) => {
  // 发送使用道具的请求
  console.log('使用道具:', item)
  // 这里需要调用后端API来使用道具
}

// 丢弃道具
const dropItem = (item) => {
  // 发送丢弃道具的请求
  console.log('丢弃道具:', item)
  // 这里需要调用后端API来丢弃道具
}

// 格式化道具类型
const formatItemType = (type) => {
  const typeMap = {
    'consumable': '消耗品',
    'equipment': '装备',
    'key': '钥匙',
    'other': '其他'
  }
  return typeMap[type] || type
}

// 获取效果目标
const getEffectTarget = (target) => {
  const targetMap = {
    'self': '自己',
    'player': '玩家',
    'property': '地产',
    'all': '全体'
  }
  return targetMap[target] || target
}

// 格式化持续时间
const formatDuration = (duration) => {
  if (duration === 'instant') {
    return '立即'
  } else if (duration.includes('_turns')) {
    return duration.replace('_turns', '回合')
  } else if (duration.includes('_turn')) {
    return duration.replace('_turn', '回合')
  } else if (duration.includes('_seconds')) {
    return duration.replace('_seconds', '秒')
  } else if (duration.includes('_second')) {
    return duration.replace('_second', '秒')
  }
  return duration
}
</script>

<style scoped>
.backpack {
  position: absolute;
  top: 20px;
  right: 20px;
  width: 350px;
  background-color: rgba(255, 255, 255, 0.9);
  border-radius: 10px;
  padding: 15px;
  box-shadow: 0 0 10px rgba(0, 0, 0, 0.3);
  z-index: 100;
}

h2 {
  margin-top: 0;
  margin-bottom: 15px;
  font-size: 20px;
  color: #333;
  text-align: center;
}

.backpack-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
  padding-bottom: 10px;
  border-bottom: 1px solid #ddd;
}

.player-info {
  display: flex;
  align-items: center;
}

.player-avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  margin-right: 10px;
}

.player-name {
  font-weight: bold;
  font-size: 16px;
  color: #333;
}

.money-info {
  display: flex;
  align-items: center;
}

.money-label {
  font-weight: bold;
  color: #666;
  margin-right: 5px;
}

.money-value {
  color: #333;
  font-size: 16px;
  font-weight: bold;
  color: #4CAF50;
}

.item-grid {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 10px;
  margin-bottom: 15px;
  max-height: 300px;
  overflow-y: auto;
}

.item-slot {
  width: 60px;
  height: 60px;
  border: 2px solid #ddd;
  border-radius: 5px;
  padding: 5px;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}

.item-slot:hover {
  border-color: #0080ff;
  background-color: rgba(0, 128, 255, 0.1);
}

.item-slot.selected {
  border-color: #ff8000;
  background-color: rgba(255, 128, 0, 0.1);
}

.item-slot.empty {
  border: 2px dashed #ddd;
  background-color: rgba(0, 0, 0, 0.05);
}

.item-icon {
  width: 30px;
  height: 30px;
  object-fit: cover;
  margin-bottom: 5px;
}

.item-count {
  font-size: 12px;
  font-weight: bold;
  color: #ff0000;
  position: relative;
  top: -2px;
}

.item-name {
  font-size: 10px;
  text-align: center;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  width: 100%;
}

.item-details {
  border-top: 1px solid #ddd;
  padding-top: 15px;
}

.item-details h3 {
  margin-top: 0;
  margin-bottom: 8px;
  font-size: 18px;
  color: #333;
}

.item-description {
  margin-bottom: 15px;
  font-size: 14px;
  color: #666;
  line-height: 1.4;
}

.item-properties {
  margin-bottom: 15px;
}

.property-item {
  display: flex;
  justify-content: space-between;
  margin-bottom: 5px;
}

.property-label {
  font-weight: bold;
  color: #666;
}

.property-value {
  color: #333;
}

.item-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
}

button {
  padding: 8px 15px;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-weight: bold;
  transition: all 0.3s ease;
}

.use-button {
  background-color: #4CAF50;
  color: white;
}

.use-button:hover:not(:disabled) {
  background-color: #45a049;
}

.drop-button {
  background-color: #f44336;
  color: white;
}

.drop-button:hover:not(:disabled) {
  background-color: #da190b;
}

button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>