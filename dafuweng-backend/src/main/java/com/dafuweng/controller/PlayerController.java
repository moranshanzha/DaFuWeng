package com.dafuweng.controller;

import com.dafuweng.model.Player;
import com.dafuweng.service.PlayerService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/players")
public class PlayerController {
    @Autowired
    private PlayerService playerService;
    
    @GetMapping
    public List<Player> getAllPlayers() {
        return playerService.getAllPlayers();
    }
    
    @GetMapping("/{id}")
    public ResponseEntity<Player> getPlayerById(@PathVariable Long id) {
        Player player = playerService.getPlayerById(id);
        if (player != null) {
            return ResponseEntity.ok(player);
        } else {
            return ResponseEntity.notFound().build();
        }
    }
    
    @GetMapping("/name/{name}")
    public ResponseEntity<Player> getPlayerByName(@PathVariable String name) {
        Player player = playerService.getPlayerByName(name);
        if (player != null) {
            return ResponseEntity.ok(player);
        } else {
            return ResponseEntity.notFound().build();
        }
    }
    
    @PostMapping
    public Player createPlayer(@RequestBody Player player) {
        return playerService.savePlayer(player);
    }
    
    @PutMapping("/{id}")
    public ResponseEntity<Player> updatePlayer(@PathVariable Long id, @RequestBody Player playerDetails) {
        Player player = playerService.getPlayerById(id);
        
        if (player != null) {
            player.setName(playerDetails.getName());
            player.setDisplayName(playerDetails.getDisplayName());
            player.setPosition(playerDetails.getPosition());
            player.setMoney(playerDetails.getMoney());
            player.setGpa(playerDetails.getGpa());
            player.setStop(playerDetails.getStop());
            player.setTurnOrder(playerDetails.getTurnOrder());
            player.setActive(playerDetails.isActive());
            player.setRole(playerDetails.getRole());
            player.setBackpack(playerDetails.getBackpack());
            
            Player updatedPlayer = playerService.savePlayer(player);
            return ResponseEntity.ok(updatedPlayer);
        } else {
            return ResponseEntity.notFound().build();
        }
    }
    
    @DeleteMapping("/{id}")
    public ResponseEntity<Void> deletePlayer(@PathVariable Long id) {
        Player player = playerService.getPlayerById(id);
        
        if (player != null) {
            playerService.deletePlayer(id);
            return ResponseEntity.noContent().build();
        } else {
            return ResponseEntity.notFound().build();
        }
    }
    
    @PutMapping("/{id}/money")
    public ResponseEntity<Player> updatePlayerMoney(@PathVariable Long id, @RequestParam int amount) {
        playerService.updatePlayerMoney(id, amount);
        return ResponseEntity.ok(playerService.getPlayerById(id));
    }
    
    @PutMapping("/{id}/position")
    public ResponseEntity<Player> updatePlayerPosition(@PathVariable Long id, @RequestParam int position) {
        playerService.updatePlayerPosition(id, position);
        return ResponseEntity.ok(playerService.getPlayerById(id));
    }
    
    @PutMapping("/{id}/gpa")
    public ResponseEntity<Player> updatePlayerGpa(@PathVariable Long id, @RequestParam double gpaChange) {
        playerService.updatePlayerGpa(id, gpaChange);
        return ResponseEntity.ok(playerService.getPlayerById(id));
    }
}