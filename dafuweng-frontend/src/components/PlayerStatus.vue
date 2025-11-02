<template>
  <div class="player-status">
    <h2>玩家状态</h2>
    
    <div v-for="(player, index) in players" :key="player.id" class="player-card" :class="{ 'active': index === currentPlayer }">
      <div class="player-avatar">
        <img :src="player.role.avatarUrl" alt="玩家头像" />
        <div v-if="player.stop" class="stop-marker">
          <img src="/images/禁止.jpg" alt="禁止" />
        </div>
      </div>
      
      <div class="player-info">
        <h3>{{ player.name }}</h3>
        
        <div class="player-stats">
          <div class="stat-item">
            <span class="stat-label">金钱:</span>
            <span class="stat-value">￥{{ player.money }}</span>
          </div>
          
          <div class="stat-item">
            <span class="stat-label">GPA:</span>
            <span class="stat-value">{{ player.gpa.toFixed(1) }}</span>
          </div>
          
          <div class="stat-item">
            <span class="stat-label">生命值:</span>
            <div class="health-bar">
              <div class="health-bar-fill" :style="{ width: `${(player.role.attribute.currentHealth / player.role.attribute.maxHealth) * 100}%` }"></div>
            </div>
            <span class="health-value">{{ player.role.attribute.currentHealth }}/{{ player.role.attribute.maxHealth }}</span>
          </div>
        </div>
        
        <div class="player-attributes">
          <div class="attribute-item">
            <span class="attribute-label">力量:</span>
            <span class="attribute-value">{{ player.role.attribute.strength }}</span>
          </div>
          
          <div class="attribute-item">
            <span class="attribute-label">智力:</span>
            <span class="attribute-value">{{ player.role.attribute.intelligence }}</span>
          </div>
          
          <div class="attribute-item">
            <span class="attribute-label">敏捷:</span>
            <span class="attribute-value">{{ player.role.attribute.agility }}</span>
          </div>
          
          <div class="attribute-item">
            <span class="attribute-label">运气:</span>
            <span class="attribute-value">{{ player.role.attribute.luck }}</span>
          </div>
          
          <div class="attribute-item">
            <span class="attribute-label">魅力:</span>
            <span class="attribute-value">{{ player.role.attribute.charm }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
// 从父组件接收的属性
const props = defineProps(['players', 'currentPlayer'])
</script>

<style scoped>
.player-status {
  position: absolute;
  top: 20px;
  left: 20px;
  width: 300px;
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

.player-card {
  display: flex;
  align-items: flex-start;
  padding: 10px;
  border-radius: 8px;
  margin-bottom: 10px;
  transition: all 0.3s ease;
}

.player-card:hover {
  background-color: rgba(0, 128, 255, 0.1);
}

.player-card.active {
  background-color: rgba(0, 128, 255, 0.2);
  border: 2px solid #0080ff;
}

.player-avatar {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  overflow: hidden;
  margin-right: 15px;
  position: relative;
}

.player-avatar img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.stop-marker {
  position: absolute;
  top: -5px;
  right: -5px;
  width: 20px;
  height: 20px;
}

.stop-marker img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.player-info {
  flex: 1;
}

h3 {
  margin-top: 0;
  margin-bottom: 8px;
  font-size: 18px;
  color: #333;
}

.player-stats {
  margin-bottom: 10px;
}

.stat-item {
  display: flex;
  justify-content: space-between;
  margin-bottom: 5px;
}

.stat-label {
  font-weight: bold;
  color: #666;
}

.stat-value {
  color: #333;
}

.health-bar {
  width: 100%;
  height: 10px;
  background-color: #eee;
  border-radius: 5px;
  overflow: hidden;
  margin: 5px 0;
}

.health-bar-fill {
  height: 100%;
  background-color: #4CAF50;
  transition: width 0.3s ease;
}

.health-value {
  font-size: 12px;
  color: #666;
  text-align: right;
}

.player-attributes {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 5px;
}

.attribute-item {
  display: flex;
  justify-content: space-between;
}

.attribute-label {
  font-size: 14px;
  color: #666;
}

.attribute-value {
  font-size: 14px;
  color: #333;
  font-weight: bold;
}
</style>