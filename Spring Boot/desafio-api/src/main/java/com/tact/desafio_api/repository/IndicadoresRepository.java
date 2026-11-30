package com.tact.desafio_api.repository;

import com.tact.desafio_api.model.IndicadoresEducacionais;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface IndicadoresRepository extends JpaRepository<IndicadoresEducacionais, Long> {

    // Método para filtrar indicadores por Estado (UF)
    List<IndicadoresEducacionais> findBySiglaUf(String siglaUf);

    // Método para filtrar por Ano
    List<IndicadoresEducacionais> findByAno(Integer ano);
}