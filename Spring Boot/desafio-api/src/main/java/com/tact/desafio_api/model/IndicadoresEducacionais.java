package com.tact.desafio_api.model;

import jakarta.persistence.*;
import lombok.Data;
import java.math.BigDecimal;

@Entity
@Table(name = "indicadores_educacionais", uniqueConstraints = {
        @UniqueConstraint(columnNames = {"ano", "sigla_uf", "nome_municipio", "rede"})
})
@Data
public class IndicadoresEducacionais {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false)
    private Integer ano;

    @Column(name = "sigla_uf", nullable = false, length = 2)
    private String siglaUf;

    @Column(name = "nome_municipio", nullable = false, length = 100)
    private String nomeMunicipio;

    @Column(nullable = false, length = 20)
    private String rede;

    @Column(name = "anos_iniciais_ideb", precision = 4, scale = 2)
    private BigDecimal anosIniciaisIdeb;

    @Column(name = "taxa_aprovacao", precision = 5, scale = 2)
    private BigDecimal taxaAprovacao;

    @Column(name = "taxa_abandono", precision = 5, scale = 2)
    private BigDecimal taxaAbandono;

    @Column(name = "numero_matriculas")
    private Long numeroMatriculas;
}