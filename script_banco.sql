CREATE DATABASE IF NOT EXISTS desafio_db;
USE desafio_db;

CREATE TABLE IF NOT EXISTS indicadores_educacionais (
    id INT AUTO_INCREMENT PRIMARY KEY,
    ano INT NOT NULL,
    sigla_uf VARCHAR(2) NOT NULL,
    nome_municipio VARCHAR(100) NOT NULL,
    rede VARCHAR(20) NOT NULL,
    anos_iniciais_ideb DECIMAL(4,2),
    taxa_aprovacao DECIMAL(5,2),
    taxa_abandono DECIMAL(5,2),
    numero_matriculas BIGINT
);

ALTER TABLE indicadores_educacionais
    ADD COLUMN IF NOT EXISTS numero_matriculas BIGINT;