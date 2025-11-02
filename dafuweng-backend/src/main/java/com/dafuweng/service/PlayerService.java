package com.dafuweng.service;

import com.dafuweng.model.Player;
import com.dafuweng.repository.PlayerRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class PlayerService {
    @Autowired
    private PlayerRepository playerRepository;
    
    public List<Player> getAllPlayers() {
        return playerRepository.findAll();
    }
    
    public Player getPlayerById(Long id) {
        return playerRepository.findById(id).orElse(null);
    }
    
    public Player getPlayerByName(String name) {
        return playerRepository.findByName(name);
    }
    
    public Player savePlayer(Player player) {
        return playerRepository.save(player);
    }
    
    public void deletePlayer(Long id) {
        playerRepository.deleteById(id);
    }
    
    public void updatePlayerMoney(Long playerId, int amount) {
        Player player = getPlayerById(playerId);
        if (player != null) {
            player.setMoney(player.getMoney() + amount);
            playerRepository.save(player);
        }
    }
    
    public void updatePlayerPosition(Long playerId, int position) {
        Player player = getPlayerById(playerId);
        if (player != null) {
            player.setPosition(position);
            playerRepository.save(player);
        }
    }
    
    public void updatePlayerGpa(Long playerId, double gpaChange) {
        Player player = getPlayerById(playerId);
        if (player != null) {
            player.setGpa(player.getGpa() + gpaChange);
            playerRepository.save(player);
        }
    }
}