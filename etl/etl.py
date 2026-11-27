import os
import pandas as pd
from conexao import conectar_banco

def extrair_dados():
    """Fase de Extração: Lê as fontes de dados (ex: INEP e IBGE/Demografia)."""
    print("📥 Extraindo dados das fontes...")

    # Criando um CSV de exemplo mais completo simulando dados reais com alguns nulos/duplicados para teste
    dados_educacao = {
        'ano': [2023, 2023, 2023, 2023],
        'sigla_uf': ['SP', 'RJ', 'MG', 'SP'],
        'nome_municipio': ['São Paulo', 'Rio de Janeiro', 'Belo Horizonte', 'São Paulo'], # Linha duplicada proposital
        'rede': ['Municipal', 'Estadual', 'Municipal', 'Municipal'],
        'anos_iniciais_ideb': [6.2, 5.1, None, 6.2], # Valor ausente simulado (None)
        'taxa_aprovacao': [95.5, 91.0, 94.2, 95.5],
        'taxa_abandono': [1.2, 2.5, 1.5, 1.2]
    }

    df = pd.DataFrame(dados_educacao)
    return df

def transformar_dados(df):
    """Fase de Transformação: Trata nulos, padroniza colunas e remove duplicidades."""
    print("🔄 Transformando e limpando os dados...")

    # 1. Padronizar nomes de colunas
    df.columns = [col.strip().lower() for col in df.columns]

    # 2. Tratar valores ausentes (ex: preencher IDEB nulo com 0 ou média, ou remover)
    df['anos_iniciais_ideb'] = df['anos_iniciais_ideb'].fillna(0.0)

    # 3. Remover duplicidades exatas no DataFrame
    df = df.drop_duplicates()

    return df

def carregar_dados(df):
    """Fase de Carga: Inserção segura no MariaDB garantindo idempotência."""
    print("💾 Carregando dados na tabela 'indicadores_educacionais'...")
    conexao = conectar_banco()
    cursor = conexao.cursor()

    try:
        for _, linha in df.iterrows():
            # Utilizando INSERT ... ON DUPLICATE KEY UPDATE para garantir idempotência
            # (Evita duplicados caso o registro com mesmo ano, uf, municipio e rede já exista)
            sql = """
                INSERT INTO indicadores_educacionais
                (ano, sigla_uf, nome_municipio, rede, anos_iniciais_ideb, taxa_aprovacao, taxa_abandono)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                anos_iniciais_ideb = VALUES(anos_iniciais_ideb),
                taxa_aprovacao = VALUES(taxa_aprovacao),
                taxa_abandono = VALUES(taxa_abandono);
            """
            valores = (
                int(linha['ano']),
                str(linha['sigla_uf']),
                str(linha['nome_municipio']),
                str(linha['rede']),
                float(linha['anos_iniciais_ideb']),
                float(linha['taxa_aprovacao']),
                float(linha['taxa_abandono'])
            )
            cursor.execute(sql, valores)

        conexao.commit()
        print("🎉 Pipeline de ETL executado e dados carregados com sucesso!")

    except Exception as e:
        conexao.rollback()
        print(f"❌ Erro ao carregar dados no banco: {e}")

    finally:
        cursor.close()
        conexao.close()

if __name__ == "__main__":
    df_extraido = extrair_dados()
    df_transformado = transformar_dados(df_extraido)
    carregar_dados(df_transformado)