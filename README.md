Plataforma desenvolvida para extração, tratamento, armazenamento e disponibilização de dados de forma eficiente e escalável. A plataforma oferece recursos avançados para análise de dados, integração com diversas fontes e suporte a diferentes formatos de dados.

 Tecnologias utilizadas:
- Python (3.8+) (Pandas, PyMySQL) para o pipeline de ETL.
- MariaDB para percistência e modelagem dos dados.
- Java Spring Boot (BackEnd / API REST) para a construção da API de serviços. (Em construção!)


 ## Como executar a ATL:

1. Certifique-se de ter o Python 3.8+ instalado. Certifique-se de ter o MariaDB rodando (sudo systemctl start mariadb) e crie o banco de dados necessário para a aplicação.
2. Crie e ative o ambiente virtual Python:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # No Windows use `venv\Scripts\activate`
   ```