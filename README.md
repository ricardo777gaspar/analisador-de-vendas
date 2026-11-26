
# Analisador de Vendas

## 1. Apresentação do projeto

O Analisador de Vendas é um software desktop desenvolvido como projeto acadêmico do curso de Ciência da Computação.

O sistema permite cadastrar produtos, registrar compras e vendas, controlar o estoque e analisar o desempenho comercial de produtos em diferentes períodos, utilizando um banco de dados relacional.

A aplicação possui interface gráfica própria e pode ser executada no Windows sem a necessidade de um navegador.

## 2. Objetivo

O objetivo do projeto é desenvolver uma solução computacional capaz de registrar, organizar e analisar dados de vendas, auxiliando na tomada de decisões comerciais.

O sistema permite identificar:

- Produtos mais vendidos;
- Produtos menos vendidos;
- Quantidade de produtos vendidos por período;
- Crescimento e queda nas vendas;
- Participação percentual de cada produto;
- Disponibilidade de produtos em estoque.

## 3. Etapas de desenvolvimento

O desenvolvimento do projeto foi organizado nas seguintes etapas:

1. Pesquisa e identificação do problema.
2. Entrevista e levantamento de necessidades.
3. Definição dos requisitos do sistema.
4. Escolha das tecnologias.
5. Modelagem e implementação do banco de dados.
6. Desenvolvimento do back-end.
7. Desenvolvimento do front-end.
8. Testes funcionais.
9. Compilação e empacotamento.
10. Documentação e entrega.

## 4. Tecnologias e ferramentas utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.14 | Linguagem de programação |
| PostgreSQL 18 | Sistema gerenciador de banco de dados |
| SQL | Manipulação e consulta de dados |
| Psycopg 3 | Integração entre Python e PostgreSQL |
| PySide6 | Desenvolvimento da interface gráfica |
| Qt 6 | Framework de interface gráfica desktop |
| QSS | Estilização dos componentes gráficos |
| Matplotlib | Geração de gráficos |
| Python-dotenv | Gerenciamento de variáveis de ambiente |
| PyInstaller | Geração do executável para Windows |
| Visual Studio Code | Ambiente de desenvolvimento |
| PowerShell | Configuração e execução de comandos |
| Git | Controle de versionamento |
| GitHub | Hospedagem do código-fonte |
| ChatGPT | Apoio ao aprendizado e desenvolvimento |

## 5. Funcionalidades

### 5.1 Dashboard

- Total de produtos cadastrados.
- Total de unidades compradas.
- Total de unidades vendidas.
- Quantidade total em estoque.
- Ranking de produtos mais vendidos.

### 5.2 Gerenciamento de produtos

- Cadastrar produtos.
- Listar produtos.
- Pesquisar produtos.
- Alterar produtos.
- Excluir produtos.
- Impedir nomes duplicados.
- Proteger produtos com compras ou vendas vinculadas.

### 5.3 Gerenciamento de compras

- Registrar compras.
- Listar compras.
- Pesquisar compras.
- Alterar compras.
- Excluir compras.
- Validar quantidades inteiras positivas.
- Selecionar datas por calendário.
- Associar compras a produtos cadastrados.
- Impedir alterações ou exclusões que resultem em estoque acumulado negativo.

### 5.4 Gerenciamento de vendas

- Registrar vendas.
- Listar vendas.
- Pesquisar vendas.
- Alterar vendas.
- Excluir vendas.
- Consultar estoque disponível.
- Validar quantidades inteiras positivas.
- Impedir vendas superiores ao estoque disponível.
- Atualizar o estoque calculado após alterações e exclusões.

### 5.5 Análise de vendas

- Consultar vendas por período.
- Filtrar por tipo de produto.
- Identificar produtos mais e menos vendidos.
- Comparar dois períodos diferentes.
- Calcular diferenças em unidades vendidas.
- Calcular crescimento e queda percentual.
- Calcular participação percentual dos produtos.
- Apresentar resultados em tabelas e gráficos.

### 5.6 Controle de estoque

- Consultar estoque individual de cada produto.
- Consultar quantidades compradas e vendidas.
- Pesquisar produtos.
- Filtrar por tipo de produto.
- Filtrar pela situação do estoque.
- Ordenar produtos por quantidade.
- Identificar estoque baixo, zerado ou negativo.

O estoque é calculado automaticamente:

    Estoque atual = Total comprado - Total vendido

Não existe uma tabela exclusiva para armazenar o saldo de estoque.

## 6. Operações CRUD

O sistema utiliza as quatro operações fundamentais de manipulação de dados:

| Operação | Significado | Comando SQL |
|---|---|---|
| Create | Criar registros | INSERT |
| Read | Consultar registros | SELECT |
| Update | Atualizar registros | UPDATE |
| Delete | Excluir registros | DELETE |

As operações CRUD são aplicadas aos módulos de Produtos, Compras e Vendas.

Os módulos Dashboard, Análises e Estoque utilizam operações de consulta e processamento de dados.

## 7. Modelagem do banco de dados

O banco de dados utiliza PostgreSQL 18 e possui três entidades principais.

### Produto

| Atributo | Tipo | Restrição |
|---|---|---|
| produto_id | INTEGER | PRIMARY KEY |
| nome | VARCHAR(100) | NOT NULL, UNIQUE |
| tipo | VARCHAR(100) | NOT NULL |

### Compra

| Atributo | Tipo | Restrição |
|---|---|---|
| compra_id | INTEGER | PRIMARY KEY |
| produto_id | INTEGER | FOREIGN KEY, NOT NULL |
| quantidade_compra | INTEGER | NOT NULL, CHECK > 0 |
| data_compra | DATE | NOT NULL |

### Venda

| Atributo | Tipo | Restrição |
|---|---|---|
| venda_id | INTEGER | PRIMARY KEY |
| produto_id | INTEGER | FOREIGN KEY, NOT NULL |
| quantidade_venda | INTEGER | NOT NULL, CHECK > 0 |
| data_venda | DATE | NOT NULL |

### Relacionamentos

- Produto e Compra: relacionamento 1:N.
- Produto e Venda: relacionamento 1:N.

```mermaid
erDiagram
    PRODUTO ||--o{ COMPRA : possui
    PRODUTO ||--o{ VENDA : possui

    PRODUTO {
        int produto_id PK
        varchar nome UK
        varchar tipo
    }

    COMPRA {
        int compra_id PK
        int produto_id FK
        int quantidade_compra
        date data_compra
    }

    VENDA {
        int venda_id PK
        int produto_id FK
        int quantidade_venda
        date data_venda
    }
```

O arquivo responsável pela criação das tabelas está localizado em:

    database/schema.sql

## 8. Estrutura do projeto

```text
Analisador de Vendas/
│
├── analise_vendas/
│   ├── frontend/
│   │   ├── app.py
│   │   └── telas/
│   │       ├── dashboard.py
│   │       ├── produtos.py
│   │       ├── compras.py
│   │       ├── vendas.py
│   │       ├── analises.py
│   │       └── estoque.py
│   │
│   ├── menus/
│   │   ├── menu_principal.py
│   │   ├── menu_produto.py
│   │   ├── menu_compra.py
│   │   ├── menu_venda.py
│   │   └── menu_analise.py
│   │
│   ├── services/
│   │   ├── produto_service.py
│   │   ├── compra_service.py
│   │   ├── venda_service.py
│   │   └── analise_service.py
│   │
│   ├── database.py
│   └── main.py
│
├── database/
│   └── schema.sql
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

### Responsabilidade dos módulos

- frontend: interface gráfica e funcionalidades desktop.
- menus: interface alternativa por terminal.
- services: regras de negócio da versão de terminal.
- database.py: gerenciamento da conexão com PostgreSQL.
- schema.sql: estrutura do banco de dados.
- requirements.txt: dependências do projeto.
- .env.example: modelo de configuração da conexão.

Na versão atual, parte das consultas SQL e das regras de negócio também está implementada diretamente nas classes da interface gráfica.

---

# 9. Manual de instalação do aplicativo

Este manual foi desenvolvido para auxiliar professores, avaliadores e demais usuários na instalação e utilização do sistema.

Existem duas formas de executar o Analisador de Vendas:

- Opção A: utilizar o executável para Windows.
- Opção B: executar diretamente pelo código-fonte.

Para usuários que desejam apenas utilizar o aplicativo, recomenda-se a Opção A.

## 9.1 Requisitos mínimos

- Sistema operacional Windows 10 ou Windows 11, 64 bits.
- PostgreSQL 18 instalado.
- Espaço disponível para instalação.
- Permissão para instalar programas no computador.

O executável não exige a instalação do Python ou do Visual Studio Code.

Entretanto, o PostgreSQL é obrigatório para o funcionamento da versão atual.

## 9.2 Instalação do PostgreSQL

### Passo 1 - Realizar o download

Acesse o site oficial do PostgreSQL:

https://www.postgresql.org/download/windows/

Selecione o instalador para Windows e a versão PostgreSQL 18.

### Passo 2 - Executar o instalador

Abra o arquivo baixado e siga as instruções de instalação.

Mantenha selecionados os seguintes componentes:

- PostgreSQL Server;
- pgAdmin 4;
- Command Line Tools.

O Stack Builder é opcional e não é necessário para este projeto.

### Passo 3 - Definir a senha

Durante a instalação, será solicitada uma senha para o usuário administrador postgres.

Defina uma senha própria e guarde-a em um local seguro.

Essa senha será utilizada posteriormente na configuração do aplicativo.

### Passo 4 - Configurar a porta

A porta padrão do PostgreSQL é:

    5432

Recomenda-se manter essa porta caso não exista outra instância do PostgreSQL utilizando-a.

Se outra porta for escolhida, será necessário informar o mesmo número no arquivo .env.

### Passo 5 - Finalizar a instalação

Conclua o processo de instalação.

O PostgreSQL normalmente será configurado como um serviço do Windows, permitindo sua execução em segundo plano.

## 9.3 Criação do banco de dados

### Passo 1 - Abrir o pgAdmin 4

Após instalar o PostgreSQL, procure pelo pgAdmin 4 no menu Iniciar do Windows.

Abra o programa.

### Passo 2 - Conectar ao servidor

Na lateral esquerda do pgAdmin:

1. Expanda a opção Servers.
2. Selecione PostgreSQL 18.
3. Informe a senha definida durante a instalação, caso seja solicitada.

Caso o servidor não apareça, será necessário registrá-lo no pgAdmin utilizando o endereço localhost, a porta configurada e o usuário postgres.

### Passo 3 - Criar o banco de dados

1. Clique com o botão direito sobre Databases.
2. Selecione Create.
3. Selecione Database.
4. Informe o seguinte nome:

    analisador_vendas

5. Clique em Save.

Também é possível criar o banco utilizando SQL:

```sql
CREATE DATABASE analisador_vendas;
```

### Passo 4 - Criar as tabelas

Após criar o banco de dados:

1. Selecione o banco analisador_vendas.
2. Clique com o botão direito sobre ele.
3. Selecione Query Tool.
4. Abra o arquivo database/schema.sql disponibilizado neste repositório.
5. Copie todo o conteúdo do arquivo.
6. Cole o conteúdo na ferramenta Query Tool.
7. Execute o código utilizando o botão de execução ou a tecla F5.

É importante executar o schema.sql dentro do banco analisador_vendas, e não no banco padrão postgres.

Após a execução, as seguintes tabelas deverão existir:

- produto;
- compra;
- venda.

Para visualizar as tabelas no pgAdmin, acesse:

    Databases
        analisador_vendas
            Schemas
                public
                    Tables

O banco será criado sem registros de compras, vendas ou produtos, permitindo que cada usuário utilize sua própria base de dados.

## 9.4 Opção A - Instalação pelo executável

### Passo 1 - Obter o aplicativo

Caso o pacote executável esteja disponível na seção Releases deste repositório, realize seu download.

O executável também poderá ser disponibilizado separadamente pelo responsável pelo projeto.

Extraia todos os arquivos do pacote para uma pasta de sua preferência.

A estrutura deverá ser semelhante a:

```text
Analisador de Vendas/
├── _internal/
├── Analisador de Vendas.exe
└── .env
```

A pasta _internal contém as bibliotecas necessárias para o funcionamento do aplicativo.

Não exclua essa pasta e não mova somente o arquivo executável para outro diretório.

### Passo 2 - Configurar a conexão

Crie um arquivo chamado .env na mesma pasta do executável.

Utilize o arquivo .env.example do repositório como modelo.

Preencha o arquivo conforme o exemplo:

```ini
DB_HOST=localhost
DB_PORT=5432
DB_NAME=analisador_vendas
DB_USER=postgres
DB_PASSWORD=SUA_SENHA
```

Substitua SUA_SENHA pela senha definida durante a instalação do PostgreSQL.

Caso tenha escolhido uma porta diferente de 5432, altere também o campo DB_PORT.

Certifique-se de que o arquivo foi salvo como .env, e não como .env.txt.

### Passo 3 - Executar o aplicativo

Com o PostgreSQL em funcionamento:

1. Abra a pasta do aplicativo.
2. Clique duas vezes em Analisador de Vendas.exe.
3. Aguarde o carregamento da interface.

O Dashboard será apresentado automaticamente.

Como o banco foi criado sem registros, os indicadores inicialmente apresentarão valores iguais a zero.

### Passo 4 - Criar um atalho

Para facilitar o acesso:

1. Clique com o botão direito sobre o executável.
2. Selecione Mostrar mais opções, caso necessário.
3. Selecione Enviar para.
4. Selecione Área de trabalho (criar atalho).

## 9.5 Opção B - Execução pelo código-fonte

Esta opção é destinada a desenvolvedores e avaliadores que desejam analisar ou modificar o código do projeto.

### Passo 1 - Instalar o Python

Acesse:

https://www.python.org/downloads/

Instale o Python 3.14.

Durante a instalação, habilite a opção de adicionar o Python ao PATH, caso esteja disponível.

Verifique a instalação pelo terminal:

```powershell
python --version
```

### Passo 2 - Obter o código-fonte

Realize o download do repositório pelo GitHub, utilizando:

    Code > Download ZIP

Extraia o conteúdo para uma pasta de sua preferência.

Também é possível clonar o repositório utilizando Git.

### Passo 3 - Instalar as dependências

Abra o terminal na pasta principal do projeto.

Execute:

```powershell
python -m pip install -r requirements.txt
```

As dependências serão instaladas automaticamente.

### Passo 4 - Configurar o banco de dados

Siga as instruções das seções 9.2 e 9.3 para instalar o PostgreSQL e criar o banco de dados.

### Passo 5 - Configurar as variáveis de ambiente

Na pasta principal do projeto, copie o arquivo .env.example:

```powershell
Copy-Item ".env.example" ".env"
```

Edite o novo arquivo .env com as informações do PostgreSQL instalado em seu computador.

### Passo 6 - Executar a interface gráfica

Na pasta principal do projeto, execute:

```powershell
python analise_vendas/frontend/app.py
```

A interface gráfica será aberta.

### Passo 7 - Executar a versão de terminal

Opcionalmente, o sistema também possui uma versão de terminal.

Execute:

```powershell
python analise_vendas/main.py
```

## 10. Gerando o executável

O executável pode ser gerado utilizando PyInstaller.

Na pasta principal do projeto, execute:

```powershell
cd analise_vendas
```

Em seguida:

```powershell
python -m PyInstaller --noconfirm --onedir --windowed --name "Analisador de Vendas" --paths "." frontend/app.py
```

Após a compilação, o aplicativo estará localizado em:

    analise_vendas/dist/Analisador de Vendas/

Copie o arquivo .env para a pasta do executável:

```powershell
Copy-Item "..\.env" ".\dist\Analisador de Vendas\.env" -Force
```

O arquivo .env contém credenciais privadas e não deve ser incluído em pacotes públicos de distribuição.

Para distribuir o aplicativo, disponibilize a pasta completa do executável com um arquivo de configuração de exemplo, sem senhas reais.

## 11. Manual básico de utilização

### Primeiro acesso

Após iniciar o aplicativo, recomenda-se seguir esta sequência:

1. Acessar Produtos.
2. Cadastrar os produtos desejados.
3. Acessar Compras.
4. Registrar as quantidades adquiridas.
5. Acessar Vendas.
6. Registrar as quantidades vendidas.
7. Acessar Estoque.
8. Conferir os saldos disponíveis.
9. Acessar Análises.
10. Selecionar os períodos desejados.

### Exemplo prático

Cadastre um produto:

- Nome: Lápis.
- Tipo: Papelaria.

Registre uma compra:

- Produto: Lápis.
- Quantidade: 100 unidades.

Registre uma venda:

- Produto: Lápis.
- Quantidade: 30 unidades.

O estoque deverá apresentar:

    Total comprado: 100
    Total vendido: 30
    Estoque atual: 70

Na tela de Análises, selecione um período que inclua a data da venda.

O sistema apresentará as 30 unidades vendidas na tabela e no gráfico.

## 12. Regras de negócio

- Todo produto deve possuir nome e tipo.
- O nome do produto deve ser único.
- Toda compra deve estar associada a um produto existente.
- Toda venda deve estar associada a um produto existente.
- As quantidades devem ser números inteiros positivos.
- Compras e vendas devem possuir datas válidas.
- Uma venda não pode ultrapassar o estoque acumulado disponível.
- Alterações ou exclusões de compras não podem resultar em estoque acumulado negativo.
- Produtos com movimentações vinculadas não podem ser excluídos.
- A exclusão de uma venda devolve suas unidades ao estoque calculado.
- O estoque é calculado pelas movimentações de compras e vendas.

## 13. Segurança e privacidade

As credenciais de acesso ao PostgreSQL são armazenadas em variáveis de ambiente.

O arquivo .env não é disponibilizado no repositório.

O arquivo .env.example contém somente informações ilustrativas.

As consultas SQL utilizam parâmetros para o envio de valores ao banco de dados.

O banco de dados é criado localmente em cada computador, permitindo que cada usuário possua seus próprios registros.

O repositório não deve conter:

- Senhas reais;
- Credenciais de acesso;
- Dados confidenciais de empresas;
- Backups de bancos de dados;
- Arquivos de configuração privados.

## 14. Solução de problemas

### Erro de conexão com PostgreSQL

Verifique:

- Se o PostgreSQL está instalado.
- Se o serviço PostgreSQL está em execução.
- Se o arquivo .env está no diretório correto.
- Se a porta está correta.
- Se o nome do banco está correto.
- Se o usuário e a senha estão corretos.

Para verificar os serviços do Windows, pressione Windows + R e execute:

    services.msc

Localize o serviço correspondente ao PostgreSQL e verifique se está em execução.

Também é possível testar a porta pelo PowerShell:

```powershell
Test-NetConnection localhost -Port 5432
```

Caso tenha configurado outra porta, substitua 5432 pelo número correspondente.

O resultado esperado é:

    TcpTestSucceeded : True

Esse resultado confirma que a porta está acessível, mas não garante que as credenciais estejam corretas.

### Erro: database does not exist

O banco analisador_vendas ainda não foi criado ou o nome informado no arquivo .env está incorreto.

### Erro: relation does not exist

As tabelas ainda não foram criadas.

Execute o arquivo schema.sql dentro do banco analisador_vendas.

### Erro de autenticação

Verifique o usuário e a senha informados no arquivo .env.

### Erro: ModuleNotFoundError

Caso esteja executando pelo código-fonte, instale as dependências:

```powershell
python -m pip install -r requirements.txt
```

### O executável não abre

Verifique se todos os arquivos foram extraídos corretamente e se a pasta _internal está no mesmo diretório do executável.

### Estoque insuficiente

Registre uma compra do produto antes de realizar a venda ou informe uma quantidade compatível com o estoque disponível.

## 15. Conceitos acadêmicos aplicados

Durante o desenvolvimento foram aplicados conceitos de:

- Engenharia de software;
- Levantamento de requisitos;
- Modelagem de banco de dados;
- Banco de dados relacional;
- Chaves primárias e estrangeiras;
- Integridade referencial;
- Operações CRUD;
- Consultas SQL;
- Funções de agregação;
- Programação orientada a objetos;
- Programação orientada a eventos;
- Modularização de código;
- Tratamento de exceções;
- Validação de dados;
- Regras de negócio;
- Desenvolvimento de interfaces gráficas;
- Visualização de dados;
- Controle de versionamento;
- Empacotamento de software.

## 16. Status do projeto

A versão atual possui:

- [x] Banco de dados implementado.
- [x] Conexão com PostgreSQL.
- [x] Versão de terminal.
- [x] Gerenciamento de produtos.
- [x] Gerenciamento de compras.
- [x] Gerenciamento de vendas.
- [x] Controle de estoque.
- [x] Dashboard.
- [x] Interface gráfica desktop.
- [x] Gráficos de análise.
- [x] Comparação de períodos.
- [x] Geração de executável.
- [x] Execução local do aplicativo.
- [ ] Testes automatizados.
- [ ] Instalador automatizado.
- [ ] Distribuição pública do executável.

## 17. Melhorias futuras

- Exportação de relatórios em PDF e Excel.
- Controle de usuários e permissões.
- Cadastro de fornecedores.
- Cadastro de clientes.
- Controle financeiro.
- Análise de faturamento e lucratividade.
- Centralização das consultas SQL na camada de serviços.
- Validação cronológica das movimentações de estoque.
- Proteção adicional contra operações simultâneas.
- Suporte a banco de dados SQLite.
- Desenvolvimento de instalador automatizado.

## 18. Projeto acadêmico

Projeto desenvolvido como atividade acadêmica do curso de Ciência da Computação.

O software foi desenvolvido com o propósito de aplicar conhecimentos de programação, banco de dados, engenharia de software e análise de dados na resolução de problemas comerciais.
