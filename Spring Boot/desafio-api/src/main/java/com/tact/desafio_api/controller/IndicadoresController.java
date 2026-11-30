package com.tact.desafio_api.controller;

import com.tact.desafio_api.model.IndicadoresEducacionais;
import com.tact.desafio_api.repository.IndicadoresRepository;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/indicadores")
@CrossOrigin(origins = "*") // Permite acesso futuro pelo frontend/dashboard
public class IndicadoresController {

    private final IndicadoresRepository repository;

    public IndicadoresController(IndicadoresRepository repository) {
        this.repository = repository;
    }

    // Endpoint para listar todos os indicadores
    @GetMapping
    public List<IndicadoresEducacionais> listarTodos() {
        return repository.findAll();
    }

    // Endpoint para filtrar por Estado (ex: /api/indicadores/estado/SP)
    @GetMapping("/estado/{uf}")
    public List<IndicadoresEducacionais> listarPorEstado(@PathVariable String uf) {
        return repository.findBySiglaUf(uf.toUpperCase());
    }

    // Endpoint para filtrar por Ano (ex: /api/indicadores/ano/2023)
    @GetMapping("/ano/{ano}")
    public List<IndicadoresEducacionais> listarPorAno(@PathVariable Integer ano) {
        return repository.findByAno(ano);
    }
}