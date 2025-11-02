package com.dafuweng.service;

import com.dafuweng.model.Role;
import com.dafuweng.repository.RoleRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class RoleService {
    @Autowired
    private RoleRepository roleRepository;
    
    public List<Role> getAllRoles() {
        return roleRepository.findAll();
    }
    
    public Role getRoleById(Long id) {
        return roleRepository.findById(id).orElse(null);
    }
    
    public Role getRoleByName(String name) {
        return roleRepository.findByName(name);
    }
    
    public Role saveRole(Role role) {
        return roleRepository.save(role);
    }
    
    public void deleteRole(Long id) {
        roleRepository.deleteById(id);
    }
}