package com.dafuweng.controller;

import com.dafuweng.model.BackpackItem;
import com.dafuweng.service.BackpackService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/backpack")
public class BackpackController {
    @Autowired
    private BackpackService backpackService;
    
    @GetMapping("/player/{playerId}")
    public List<BackpackItem> getBackpackByPlayerId(@PathVariable Long playerId) {
        return backpackService.getBackpackByPlayerId(playerId);
    }
    
    @PostMapping("/add")
    public ResponseEntity<BackpackItem> addItemToBackpack(
            @RequestParam Long playerId, 
            @RequestParam Long itemId, 
            @RequestParam int quantity) {
        
        BackpackItem item = backpackService.addItemToBackpack(playerId, itemId, quantity);
        if (item != null) {
            return ResponseEntity.ok(item);
        } else {
            return ResponseEntity.badRequest().build();
        }
    }
    
    @DeleteMapping("/remove/{backpackItemId}")
    public ResponseEntity<Void> removeItemFromBackpack(@PathVariable Long backpackItemId) {
        boolean result = backpackService.removeItemFromBackpack(backpackItemId);
        if (result) {
            return ResponseEntity.noContent().build();
        } else {
            return ResponseEntity.notFound().build();
        }
    }
    
    @PostMapping("/use/{backpackItemId}")
    public ResponseEntity<Void> useItem(@PathVariable Long backpackItemId) {
        boolean result = backpackService.useItem(backpackItemId);
        if (result) {
            return ResponseEntity.noContent().build();
        } else {
            return ResponseEntity.notFound().build();
        }
    }
    
    @PostMapping("/equip/{backpackItemId}")
    public ResponseEntity<Void> equipItem(@PathVariable Long backpackItemId) {
        boolean result = backpackService.equipItem(backpackItemId);
        if (result) {
            return ResponseEntity.noContent().build();
        } else {
            return ResponseEntity.notFound().build();
        }
    }
}