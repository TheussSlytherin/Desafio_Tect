# Dashboard de Indicadores Educacionais

Monorepo com uma API REST em Spring Boot, persistência MariaDB e um dashboard
interativo em Streamlit. A API entrega os indicadores em JSON; o Streamlit
consome esse endpoint, permite filtrar por estado e ano e apresenta métricas,
gráficos e uma tabela.

> **Dados de demonstração:** se a tabela estiver vazia, o Spring Boot carrega
> automaticamente 12 registros ilustrativos na inicialização. Eles servem para
> demonstrar o funcionamento do dashboard e não são estatísticas oficiais.

## Arquitetura e estrutura

```text
.
├── dados_educacao.csv
├── etl/                                  # Pipeline ETL Python (opcional)
├── frontend/
│   ├── app.py                            # Entrada do Streamlit
│   ├── components/dashboard.py           # Interface, métricas e gráficos
│   ├── logic/indicadores.py              # Filtros e cálculos
│   ├── services/indicadores_api.py       # Cliente HTTP da API
│   └── requirements.txt
├── script_banco.sql                      # Criação do banco e da tabela
└── Spring Boot/desafio-api/
    ├── pom.xml
    └── src/main/
        ├── java/com/tact/desafio_api/    # API, entidade, Repository e carga inicial
        └── resources/application.properties
```

O fluxo principal é navegador → servidor Streamlit → API Spring Boot → MariaDB.
O Streamlit chama `GET /api/indicadores`; o backend consulta o banco via Spring
Data JPA/Hibernate e devolve JSON. O navegador não acessa o banco diretamente.
O ETL é um processo separado e **não é necessário** para iniciar o site.

## Requisitos

- Java 21 (recomendado; a compilação está configurada para Java 21).
- MariaDB em execução local ou acessível pela máquina da aplicação.
- Python 3.8 ou superior.
- Linux/macOS para os comandos abaixo; no Windows, use o terminal apropriado e
  `mvnw.cmd` no lugar de `./mvnw`.

O projeto inclui Maven Wrapper, portanto não é necessário instalar Maven
globalmente. O JDK, por outro lado, precisa estar instalado.

## 1. Preparar o MariaDB

Inicie o serviço MariaDB. Em distribuições Linux com systemd:

```bash
sudo systemctl start mariadb
```

Crie o banco e a tabela usando o script da raiz do repositório:

```bash
sudo mariadb < script_banco.sql
```

Se sua instalação exige autenticação por senha, use:

```bash
mariadb -u root -p < script_banco.sql
```

O script cria o banco `desafio_db` e a tabela `indicadores_educacionais`. A
aplicação também usa `spring.jpa.hibernate.ddl-auto=update` para criar/atualizar
a tabela conforme a entidade, mas o banco precisa existir antes da conexão.

### Credenciais da aplicação

As configurações atuais estão em
`Spring Boot/desafio-api/src/main/resources/application.properties`:

```properties
spring.datasource.url=jdbc:mariadb://localhost:3306/desafio_db
spring.datasource.username=root
spring.datasource.password=
server.port=8080
```

Elas assumem MariaDB em `localhost:3306`, usuário `root` e senha vazia. Se o
seu MariaDB usa outra porta, usuário ou senha, ajuste essas propriedades antes
de iniciar a API. Não use `root` ou senha vazia em produção; configure um
usuário de privilégios mínimos e proteja as credenciais.

## 2. Iniciar a API Spring Boot

Abra um terminal na raiz do repositório e execute:

```bash
cd "Spring Boot/desafio-api"
./mvnw spring-boot:run
```

Na primeira inicialização, o Spring conecta ao banco, cria/atualiza a tabela e
`CargaInicialIndicadores` verifica se ela está vazia. Se estiver, insere os
registros ilustrativos. Quando já existem dados, a carga é ignorada.

Com a API em execução, confira a resposta JSON:

```text
http://localhost:8080/api/indicadores
```

### Endpoints disponíveis

| Método | Endpoint | Descrição |
|---|---|---|
| `GET` | `/api/indicadores` | Lista todos os indicadores. |
| `GET` | `/api/indicadores/estado/SP` | Filtra pelo estado (substitua `SP` pela UF desejada). |
| `GET` | `/api/indicadores/ano/2023` | Filtra pelo ano informado. |

## 3. Iniciar o dashboard Streamlit

Mantenha a API em execução e abra outro terminal na raiz do repositório:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r frontend/requirements.txt
streamlit run frontend/app.py
```

O terminal informa o endereço local do dashboard (normalmente
`http://localhost:8501`). Acesse-o no navegador. No Windows, a ativação do
ambiente virtual é:

```powershell
venv\Scripts\Activate.ps1
```

Por padrão, o Streamlit consulta `http://localhost:8080/api/indicadores`. Para
apontar para outro endereço, defina `FRONTEND_API_URL` **no ambiente do
processo Streamlit** antes de iniciá-lo:

```bash
export FRONTEND_API_URL="http://localhost:8080/api/indicadores"
streamlit run frontend/app.py
```

O dashboard mantém os dados em cache por 60 segundos; use **Atualizar dados**
na barra lateral para limpar o cache e fazer uma nova consulta. Erros de
conexão, timeout, respostas HTTP 4xx/5xx e JSON inválido são apresentados na
interface.

## 4. Testar o backend

Para compilar e executar os testes, a partir da pasta da API:

```bash
cd "Spring Boot/desafio-api"
./mvnw test
```

O teste existente valida que o contexto Spring inicia. Ele não substitui testes
específicos dos endpoints ou da carga inicial.

## ETL opcional

Os arquivos em `etl/` contêm um pipeline Python que extrai dados de exemplo,
remove duplicidades, trata IDEB ausente e faz carga no MariaDB. Esse processo é
independente do dashboard: a carga inicial do Spring Boot já fornece dados
para visualizar a interface.

Antes de executar o ETL, instale suas dependências no ambiente virtual:

```bash
pip install pandas pymysql
```

**Atenção:** atualmente `etl/conexao.py` aponta para o banco `db_tact_educacao`,
mas a API e `script_banco.sql` usam `desafio_db`. Para usar o ETL no mesmo banco,
ajuste a configuração `database` em `etl/conexao.py` para `desafio_db` e
confirme que as credenciais correspondem às do MariaDB. O ETL também usa dados
definidos no próprio código; apesar de existir `dados_educacao.csv`, o script
atual ainda não o lê. A carga inicial e o ETL são caminhos separados de
ingestão.

## Solução de problemas

- **A API não inicia / erro de conexão JDBC:** confirme que MariaDB está ativo,
  que `desafio_db` existe e que URL, usuário e senha em `application.properties`
  estão corretos.
- **Erro de autenticação:** configure usuário/senha válidos para o MariaDB;
  o padrão do projeto (`root` sem senha) pode não corresponder à sua instalação.
- **Dashboard diz que não consegue conectar:** deixe o backend em execução na
  porta `8080`, confira `http://localhost:8080/api/indicadores` e verifique
  `FRONTEND_API_URL`.
- **Resposta vazia:** a carga de demonstração roda apenas quando a tabela está
  vazia na inicialização. Se a tabela já contém dados, mesmo que não sejam os
  esperados, a carga é ignorada. Confira o banco selecionado e os registros
  diretamente no MariaDB.
- **Erro de compilação envolvendo Lombok ou `TypeTag :: UNKNOWN`:** confira
  `java -version` e `./mvnw -version`. O projeto compila para Java 21 e declara
  Lombok `1.18.48` para compatibilidade com JDKs recentes.
- **Dashboard e API em computadores/containers diferentes:** `localhost`
  aponta para o próprio ambiente de cada processo. Configure
  `FRONTEND_API_URL` com um hostname acessível pelo servidor Streamlit e
  confirme que a porta `8080` está exposta.

## Observações para produção

- Trocar credenciais locais por variáveis de ambiente ou secret manager.
- Restringir `@CrossOrigin(origins = "*")` às origens autorizadas.
- Avaliar `ddl-auto=validate` e migrações versionadas (Flyway/Liquibase) em vez
  de atualização automática do schema.
- Desabilitar `spring.jpa.show-sql` e revisar logging/observabilidade.
- Substituir dados de demonstração por uma fonte oficial e documentar sua
  procedência.
