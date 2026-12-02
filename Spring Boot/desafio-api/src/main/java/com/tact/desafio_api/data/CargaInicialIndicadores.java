package com.tact.desafio_api.data;

import com.tact.desafio_api.model.IndicadoresEducacionais;
import com.tact.desafio_api.repository.IndicadoresRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.boot.CommandLineRunner;
import org.springframework.stereotype.Component;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;
import java.util.List;

@Component
public class CargaInicialIndicadores implements CommandLineRunner {

    private static final Logger log = LoggerFactory.getLogger(CargaInicialIndicadores.class);

    private final IndicadoresRepository repository;

    public CargaInicialIndicadores(IndicadoresRepository repository) {
        this.repository = repository;
    }

    @Override
    @Transactional
    public void run(String... args) {
        if (repository.count() > 0) {
            log.info("A tabela de indicadores já contém dados; a carga inicial foi ignorada.");
            return;
        }

        List<IndicadoresEducacionais> exemplos = criarDadosDeExemplo();
        repository.saveAll(exemplos);
        log.info("Carga inicial concluída: {} indicadores de demonstração inseridos.", exemplos.size());
    }

    private List<IndicadoresEducacionais> criarDadosDeExemplo() {
        // Valores ilustrativos para demonstração; não representam uma fonte oficial.
        return List.of(
                criarIndicador(2022, "SP", "São Paulo", "Municipal", "6.1", "95.2", "1.3", 620_000L),
                criarIndicador(2023, "SP", "São Paulo", "Municipal", "6.3", "95.7", "1.1", 635_000L),
                criarIndicador(2022, "RJ", "Rio de Janeiro", "Municipal", "5.4", "92.1", "2.2", 315_000L),
                criarIndicador(2023, "RJ", "Rio de Janeiro", "Municipal", "5.6", "92.8", "2.0", 322_000L),
                criarIndicador(2022, "MG", "Belo Horizonte", "Municipal", "6.0", "94.4", "1.5", 108_000L),
                criarIndicador(2023, "MG", "Belo Horizonte", "Municipal", "6.2", "95.0", "1.3", 111_000L),
                criarIndicador(2022, "PR", "Curitiba", "Municipal", "6.3", "96.0", "0.9", 72_000L),
                criarIndicador(2023, "PR", "Curitiba", "Municipal", "6.5", "96.4", "0.8", 74_000L),
                criarIndicador(2022, "BA", "Salvador", "Municipal", "4.8", "89.7", "3.1", 128_000L),
                criarIndicador(2023, "BA", "Salvador", "Municipal", "5.0", "90.5", "2.8", 131_000L),
                criarIndicador(2022, "PE", "Recife", "Municipal", "5.2", "91.3", "2.5", 67_000L),
                criarIndicador(2023, "PE", "Recife", "Municipal", "5.4", "92.0", "2.2", 69_000L)
        );
    }

    private IndicadoresEducacionais criarIndicador(
            int ano,
            String uf,
            String municipio,
            String rede,
            String ideb,
            String taxaAprovacao,
            String taxaAbandono,
            long numeroMatriculas
    ) {
        IndicadoresEducacionais indicador = new IndicadoresEducacionais();
        indicador.setAno(ano);
        indicador.setSiglaUf(uf);
        indicador.setNomeMunicipio(municipio);
        indicador.setRede(rede);
        indicador.setAnosIniciaisIdeb(new BigDecimal(ideb));
        indicador.setTaxaAprovacao(new BigDecimal(taxaAprovacao));
        indicador.setTaxaAbandono(new BigDecimal(taxaAbandono));
        indicador.setNumeroMatriculas(numeroMatriculas);
        return indicador;
    }
}
