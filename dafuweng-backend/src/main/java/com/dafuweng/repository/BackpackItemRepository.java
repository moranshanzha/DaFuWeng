package com.dafuweng.repository;

import com.dafuweng.model.BackpackItem;
import com.dafuweng.model.Player;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface BackpackItemRepository extends JpaRepository<BackpackItem, Long> {
    List<BackpackItem> findByPlayer(Player player);
}