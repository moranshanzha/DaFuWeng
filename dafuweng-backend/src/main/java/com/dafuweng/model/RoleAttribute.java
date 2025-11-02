package com.dafuweng.model;

import jakarta.persistence.*;

@Entity
public class RoleAttribute {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    private int strength; // 力量
    private int intelligence; // 智力
    private int agility; // 敏捷
    private int luck; // 运气
    private int charm; // 魅力
    
    private int maxHealth; // 最大生命值
    private int currentHealth; // 当前生命值
    
    private int baseMoney; // 初始金钱
    
    // Getters and Setters
    public Long getId() {
        return id;
    }
    
    public void setId(Long id) {
        this.id = id;
    }
    
    public int getStrength() {
        return strength;
    }
    
    public void setStrength(int strength) {
        this.strength = strength;
    }
    
    public int getIntelligence() {
        return intelligence;
    }
    
    public void setIntelligence(int intelligence) {
        this.intelligence = intelligence;
    }
    
    public int getAgility() {
        return agility;
    }
    
    public void setAgility(int agility) {
        this.agility = agility;
    }
    
    public int getLuck() {
        return luck;
    }
    
    public void setLuck(int luck) {
        this.luck = luck;
    }
    
    public int getCharm() {
        return charm;
    }
    
    public void setCharm(int charm) {
        this.charm = charm;
    }
    
    public int getMaxHealth() {
        return maxHealth;
    }
    
    public void setMaxHealth(int maxHealth) {
        this.maxHealth = maxHealth;
    }
    
    public int getCurrentHealth() {
        return currentHealth;
    }
    
    public void setCurrentHealth(int currentHealth) {
        this.currentHealth = currentHealth;
    }
    
    public int getBaseMoney() {
        return baseMoney;
    }
    
    public void setBaseMoney(int baseMoney) {
        this.baseMoney = baseMoney;
    }
}