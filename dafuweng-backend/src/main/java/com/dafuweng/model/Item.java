package com.dafuweng.model;

import jakarta.persistence.*;

@Entity
public class Item {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    private String name;
    private String displayName;
    private String iconUrl;
    private String description;
    private String type;
    
    private int effectValue;
    private String effectTarget;
    private String effectDuration;
    
    private int price;
    private int maxStackSize;
    
    // Getters and Setters
    public Long getId() {
        return id;
    }
    
    public void setId(Long id) {
        this.id = id;
    }
    
    public String getName() {
        return name;
    }
    
    public void setName(String name) {
        this.name = name;
    }
    
    public String getDisplayName() {
        return displayName;
    }
    
    public void setDisplayName(String displayName) {
        this.displayName = displayName;
    }
    
    public String getIconUrl() {
        return iconUrl;
    }
    
    public void setIconUrl(String iconUrl) {
        this.iconUrl = iconUrl;
    }
    
    public String getDescription() {
        return description;
    }
    
    public void setDescription(String description) {
        this.description = description;
    }
    
    public String getType() {
        return type;
    }
    
    public void setType(String type) {
        this.type = type;
    }
    
    public int getEffectValue() {
        return effectValue;
    }
    
    public void setEffectValue(int effectValue) {
        this.effectValue = effectValue;
    }
    
    public String getEffectTarget() {
        return effectTarget;
    }
    
    public void setEffectTarget(String effectTarget) {
        this.effectTarget = effectTarget;
    }
    
    public String getEffectDuration() {
        return effectDuration;
    }
    
    public void setEffectDuration(String effectDuration) {
        this.effectDuration = effectDuration;
    }
    
    public int getPrice() {
        return price;
    }
    
    public void setPrice(int price) {
        this.price = price;
    }
    
    public int getMaxStackSize() {
        return maxStackSize;
    }
    
    public void setMaxStackSize(int maxStackSize) {
        this.maxStackSize = maxStackSize;
    }
}