# Petstore API Test Automation

[Português](README.md) | [English](README.en.md)

Projeto de automação de testes de API REST desenvolvido para a **Swagger Petstore**, utilizando Python, Pytest e Requests.

O projeto cobre cenários positivos e negativos dos principais recursos da API e possui integração contínua com GitHub Actions, além da geração automática de relatórios HTML dos testes.

## Visão geral

A suíte de testes cobre atualmente os seguintes recursos da API:

- Pet
- Store
- User

O projeto possui **34 testes automatizados**, cobrindo operações CRUD, autenticação, ciclo de vida de recursos e cenários com requisições inválidas.

O objetivo principal é aplicar e demonstrar práticas de automação de testes de API, organização de código, reutilização de componentes e integração contínua.

## Tecnologias

- Python 3.11
- Pytest
- Requests
- Pytest HTML
- python-dotenv
- GitHub Actions

## Estrutura do projeto

```text
.
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── api_tests/
│   ├── client/
│   │   └── api_client.py
│   │
│   ├── services/
│   │   ├── pets_service.py
│   │   ├── store_service.py
│   │   └── user_service.py
│   │
│   └── tests/
│       ├── test_pets.py
│       ├── test_store.py
│       └── test_user.py
│
├── .gitignore
├── requirements.txt
├── README.md
└── README.en.md
```

## Arquitetura

O projeto separa a comunicação HTTP, as operações da API e os cenários de teste em camadas independentes.

### Client

Localização:

```text
api_tests/client/api_client.py
```

Responsável pela comunicação HTTP com a API.

Centraliza operações comuns como:

- GET
- POST
- PUT
- DELETE
- Configuração de timeout
- Gerenciamento da URL base

Essa abordagem evita a repetição da configuração HTTP em diferentes testes.

### Services

Localização:

```text
api_tests/services/
```

A camada de serviços fornece métodos reutilizáveis para interação com os diferentes recursos da Petstore.

Entre as operações disponíveis estão:

- Criação e consulta de pets
- Atualização e exclusão de pets
- Consulta de pets por status
- Criação e consulta de pedidos
- Exclusão de pedidos
- Consulta do inventário
- Criação de usuários
- Login e logout
- Atualização e exclusão de usuários

Dessa forma, os detalhes dos endpoints permanecem separados dos cenários de teste.

### Tests

Localização:

```text
api_tests/tests/
```

Contém os cenários automatizados e suas respectivas validações.

A suíte inclui testes de operações bem-sucedidas e cenários envolvendo dados inválidos, recursos inexistentes e comportamentos esperados da API.

## Cobertura dos testes

### Pet

Os testes relacionados a Pet incluem:

- Criação de pet
- Consulta por ID
- Atualização de pet
- Exclusão de pet
- Consulta de pet excluído
- Busca por status
- ID inválido
- Pet inexistente
- Exclusão de pet inexistente
- Payload inválido
- Status inválido

### Store

Os testes relacionados a Store incluem:

- Criação de pedido
- Consulta de pedido por ID
- Exclusão de pedido
- Consulta de pedido excluído
- Consulta do inventário
- ID de pedido inválido
- Pedido inexistente
- Payload de pedido inválido

### User

Os testes relacionados a User incluem:

- Criação de usuário
- Criação de múltiplos usuários
- Consulta de usuário
- Login
- Logout
- Atualização de usuário
- Exclusão de usuário
- Exclusão de usuário inexistente
- Consulta de usuário inexistente
- Login com usuário inexistente
- Login com senha incorreta
- Atualização de usuário inexistente
- Atualização com dados inválidos
- Criação com payload inválido

## Configuração do ambiente

Clone o repositório:

```bash
git clone https://github.com/ditimon01/petstore-api-test-automation.git
```

Entre no diretório:

```bash
cd petstore-api-test-automation
```

### Criar ambiente virtual

Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

## Variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
BASE_URL=https://petstore.swagger.io/v2
```

O arquivo `.env` está incluído no `.gitignore` e não deve ser versionado.

## Executando os testes

Para executar toda a suíte:

```bash
python -m pytest api_tests/ -v
```

### Testes de Pet

```bash
python -m pytest api_tests/tests/test_pets.py -v
```

### Testes de Store

```bash
python -m pytest api_tests/tests/test_store.py -v
```

### Testes de User

```bash
python -m pytest api_tests/tests/test_user.py -v
```

## Relatório HTML

Para executar os testes e gerar um relatório HTML:

```bash
python -m pytest api_tests/ -v --html=report.html --self-contained-html
```

O relatório será gerado na raiz do projeto:

```text
report.html
```

## Integração contínua

O projeto utiliza **GitHub Actions** para executar automaticamente a suíte de testes.

A pipeline é executada em pushes e pull requests direcionados à branch `main`.

O processo de CI inclui:

1. Checkout do repositório
2. Configuração do ambiente Python
3. Instalação das dependências
4. Execução dos testes automatizados
5. Geração do relatório HTML
6. Upload do relatório como artifact do GitHub Actions

A URL base utilizada nos testes é configurada através de um GitHub Secret.

## Status atual

O projeto possui atualmente:

```text
34 testes automatizados
3 recursos da API testados
Cenários positivos e negativos
Execução automatizada com GitHub Actions
Relatórios HTML dos testes
```

## Possíveis evoluções

Entre as melhorias planejadas ou possíveis para o projeto estão:

- Parametrização de testes
- Fixtures para geração e reutilização de dados
- Geração mais robusta de dados de teste
- Validação mais estrita dos status HTTP esperados
- Validação de JSON Schema
- Validação de contratos da API
- Melhoria do sistema de logs
- Verificações de qualidade de código na pipeline
- Execução paralela de testes
- Ampliação dos cenários de borda
