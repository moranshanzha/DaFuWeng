package com.dafuweng.controller;

import com.dafuweng.model.Item;
import com.dafuweng.service.ItemService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/items")
public class ItemController {
    @Autowired
    private ItemService itemService;
    
    @GetMapping
    public List<Item> getAllItems() {
        return itemService.getAllItems();
    }
    
    @GetMapping("/{id}")
    public ResponseEntity<Item> getItemById(@PathVariable Long id) {
        Item item = itemService.getItemById(id);
        if (item != null) {
            return ResponseEntity.ok(item);
        } else {
            return ResponseEntity.notFound().build();
        }
    }
    
    @GetMapping("/name/{name}")
    public ResponseEntity<Item> getItemByName(@PathVariable String name) {
        Item item = itemService.getItemByName(name);
        if (item != null) {
            return ResponseEntity.ok(item);
        } else {
            return ResponseEntity.notFound().build();
        }
    }
    
    @PostMapping
    public Item createItem(@RequestBody Item item) {
        return itemService.saveItem(item);
    }
    
    @PutMapping("/{id}")
    public ResponseEntity<Item> updateItem(@PathVariable Long id, @RequestBody Item itemDetails) {
        Item item = itemService.getItemById(id);
        
        if (item != null) {
            item.setName(itemDetails.getName());
            item.setDisplayName(itemDetails.getDisplayName());
            item.setIconUrl(itemDetails.getIconUrl());
            item.setDescription(itemDetails.getDescription());
            item.setType(itemDetails.getType());
            item.setEffectValue(itemDetails.getEffectValue());
            item.setEffectTarget(itemDetails.getEffectTarget());
            item.setEffectDuration(itemDetails.getEffectDuration());
            item.setPrice(itemDetails.getPrice());
            item.setMaxStackSize(itemDetails.getMaxStackSize());
            
            Item updatedItem = itemService.saveItem(item);
            return ResponseEntity.ok(updatedItem);
        } else {
            return ResponseEntity.notFound().build();
        }
    }
    
    @DeleteMapping("/{id}")
    public ResponseEntity<Void> deleteItem(@PathVariable Long id) {
        Item item = itemService.getItemById(id);
        
        if (item != null) {
            itemService.deleteItem(id);
            return ResponseEntity.noContent().build();
        } else {
            return ResponseEntity.notFound().build();
        }
    }
}