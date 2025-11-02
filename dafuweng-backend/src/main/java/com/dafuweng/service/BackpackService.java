package com.dafuweng.service;

import com.dafuweng.model.BackpackItem;
import com.dafuweng.model.Item;
import com.dafuweng.model.Player;
import com.dafuweng.repository.BackpackItemRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class BackpackService {
    @Autowired
    private BackpackItemRepository backpackItemRepository;
    
    @Autowired
    private PlayerService playerService;
    
    @Autowired
    private ItemService itemService;
    
    public List<BackpackItem> getBackpackByPlayerId(Long playerId) {
        Player player = playerService.getPlayerById(playerId);
        if (player != null) {
            return backpackItemRepository.findByPlayer(player);
        }
        return null;
    }
    
    public BackpackItem addItemToBackpack(Long playerId, Long itemId, int quantity) {
        Player player = playerService.getPlayerById(playerId);
        Item item = itemService.getItemById(itemId);
        
        if (player != null && item != null) {
            List<BackpackItem> backpack = backpackItemRepository.findByPlayer(player);
            
            // 检查背包中是否已有该物品
            for (BackpackItem existingItem : backpack) {
                if (existingItem.getItem().getId().equals(itemId)) {
                    // 如果已有该物品，增加数量
                    existingItem.setQuantity(existingItem.getQuantity() + quantity);
                    return backpackItemRepository.save(existingItem);
                }
            }
            
            // 如果背包中没有该物品，创建新的背包物品
            BackpackItem newItem = new BackpackItem();
            newItem.setPlayer(player);
            newItem.setItem(item);
            newItem.setQuantity(quantity);
            newItem.setEquipped(false);
            
            return backpackItemRepository.save(newItem);
        }
        
        return null;
    }
    
    public boolean removeItemFromBackpack(Long backpackItemId) {
        BackpackItem item = backpackItemRepository.findById(backpackItemId).orElse(null);
        
        if (item != null) {
            backpackItemRepository.delete(item);
            return true;
        }
        
        return false;
    }
    
    public boolean useItem(Long backpackItemId) {
        BackpackItem item = backpackItemRepository.findById(backpackItemId).orElse(null);
        
        if (item != null && item.getQuantity() > 0) {
            // 实现物品使用逻辑
            item.setQuantity(item.getQuantity() - 1);
            
            // 如果使用后数量为0，从背包中移除
            if (item.getQuantity() == 0) {
                backpackItemRepository.delete(item);
            } else {
                backpackItemRepository.save(item);
            }
            
            return true;
        }
        
        return false;
    }
    
    public boolean equipItem(Long backpackItemId) {
        BackpackItem item = backpackItemRepository.findById(backpackItemId).orElse(null);
        
        if (item != null) {
            item.setEquipped(!item.isEquipped());
            backpackItemRepository.save(item);
            return true;
        }
        
        return false;
    }
}