<template>
  <div class="game-map">
    <!-- 地图背景 -->
    <img src="/images/地图.bmp" alt="游戏地图" class="map-background" />
    
    <!-- 地图格子 -->
    <div 
      v-for="(cell, index) in mapCells" 
      :key="index" 
      class="map-cell"
      :style="{
        left: `${cell.x}px`,
        top: `${cell.y}px`,
        width: `${cell.width}px`,
        height: `${cell.height}px`
      }"
    >
      <!-- 地产信息 -->
      <div v-if="mapStatus[index]" class="property-info">
        <div v-if="mapStatus[index].owner === -1" class="property-price">
          ￥{{ mapStatus[index].value1 }}
        </div>
        <div v-else class="property-owner">
          {{ players[mapStatus[index].owner]?.name }}*{{ mapStatus[index].level }}
        </div>
      </div>
      
      <!-- 玩家头像 -->
      <div 
        v-for="player in getPlayersAtPosition(index)" 
        :key="player.id"
        class="player-avatar"
        :style="{
          left: `${player.positionOffset.x}px`,
          top: `${player.positionOffset.y}px`,
          zIndex: player.id
        }"
      >
        <img :src="player.role.avatarUrl" alt="玩家头像" />
        <div v-if="player.stop" class="stop-marker">
          <img src="/images/禁止.jpg" alt="禁止" />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

// 地图格子坐标和尺寸
const mapCells = [
  // 顶部一行
  { x: 116, y: 8, width: 64, height: 64 },
  { x: 190, y: 8, width: 64, height: 64 },
  { x: 264, y: 8, width: 64, height: 64 },
  { x: 338, y: 8, width: 64, height: 64 },
  { x: 412, y: 8, width: 64, height: 64 },
  { x: 510, y: 8, width: 80, height: 64 },
  { x: 619, y: 8, width: 64, height: 64 },
  { x: 693, y: 8, width: 64, height: 64 },
  { x: 767, y: 8, width: 64, height: 64 },
  { x: 841, y: 8, width: 64, height: 64 },
  { x: 915, y: 8, width: 64, height: 64 },
  { x: 1015, y: 8, width: 64, height: 64 },
  
  // 右侧一列
  { x: 1015, y: 85, width: 64, height: 64 },
  { x: 1015, y: 160, width: 64, height: 64 },
  { x: 1015, y: 235, width: 64, height: 64 },
  { x: 1015, y: 310, width: 64, height: 64 },
  { x: 1015, y: 390, width: 64, height: 64 },
  { x: 1015, y: 465, width: 64, height: 64 },
  { x: 1015, y: 540, width: 64, height: 64 },
  { x: 1015, y: 611, width: 64, height: 64 },
  
  // 底部一行
  { x: 915, y: 611, width: 64, height: 64 },
  { x: 841, y: 611, width: 64, height: 64 },
  { x: 767, y: 611, width: 64, height: 64 },
  { x: 693, y: 611, width: 64, height: 64 },
  { x: 619, y: 611, width: 64, height: 64 },
  { x: 510, y: 611, width: 80, height: 64 },
  { x: 408, y: 611, width: 64, height: 64 },
  { x: 334, y: 611, width: 64, height: 64 },
  { x: 260, y: 611, width: 64, height: 64 },
  { x: 186, y: 611, width: 64, height: 64 },
  { x: 112, y: 611, width: 64, height: 64 },
  { x: 8, y: 611, width: 64, height: 64 },
  
  // 左侧一列
  { x: 8, y: 542, width: 64, height: 64 },
  { x: 8, y: 468, width: 64, height: 64 },
  { x: 8, y: 394, width: 64, height: 64 },
  { x: 8, y: 310, width: 64, height: 64 },
  { x: 8, y: 233, width: 64, height: 64 },
  { x: 8, y: 159, width: 64, height: 64 },
  { x: 8, y: 85, width: 64, height: 64 },
  { x: 8, y: 8, width: 64, height: 64 },
]

// 从父组件接收的属性
const props = defineProps(['players', 'mapStatus'])

// 计算每个位置上的玩家
const getPlayersAtPosition = (position) => {
  const playersAtPosition = props.players.filter(player => player.position === position)
  
  // 为每个玩家计算位置偏移，避免重叠
  return playersAtPosition.map((player, index) => {
    const offset = {
      x: index * 20,
      y: index * 20
    }
    return { ...player, positionOffset: offset }
  })
}
</script>

<style scoped>
.game-map {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  overflow: hidden;
}

.map-background {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.map-cell {
  position: absolute;
  border: 1px solid transparent;
  box-sizing: border-box;
}

.property-info {
  position: absolute;
  bottom: 5px;
  left: 5px;
  color: white;
  font-size: 14px;
  font-weight: bold;
  text-shadow: 1px 1px 2px black;
  z-index: 10;
}

.property-price {
  background-color: rgba(0, 0, 255, 0.7);
  padding: 2px 5px;
  border-radius: 3px;
}

.property-owner {
  background-color: rgba(255, 0, 0, 0.7);
  padding: 2px 5px;
  border-radius: 3px;
}

.player-avatar {
  position: absolute;
  width: 40px;
  height: 40px;
  border-radius: 50%;
  overflow: hidden;
  z-index: 20;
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
</style>