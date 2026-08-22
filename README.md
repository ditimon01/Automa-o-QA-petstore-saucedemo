# Automação de Testes - API e Web

Projeto de automação de testes desenvolvido em Python, cobrindo testes de API e testes End-to-End (E2E) em aplicação Web.

O projeto utiliza **Pytest, Requests, Selenium WebDriver e GitHub Actions**, com foco em organização do código, reutilização de componentes e execução automatizada dos testes em CI.

## Escopo

### Testes de API

Automação da API Swagger Petstore, cobrindo endpoints relacionados às entidades:

* User
* Pet
* Store

Os testes realizam requisições HTTP e validam respostas da API, incluindo status codes e dados retornados.

### Testes Web

Automação End-to-End utilizando o site SauceDemo.

O fluxo automatizado cobre:

1. Login do usuário
2. Seleção de produtos
3. Adição de produtos ao carrinho
4. Acesso ao carrinho
5. Checkout
6. Preenchimento dos dados
7. Finalização da compra

## Tecnologias

* Python
* Pytest
* Requests
* Selenium WebDriver
* GitHub Actions

## Estrutura do projeto

```text
.
├── .github/
│   └── workflows/
│
├── api_tests/
│   ├── client/
│   ├── services/
│   └── tests/
│
├── web_tests/
├── conftest.py
├── requirements.txt
└── README.md
```

### API Tests

A automação da API utiliza separação de responsabilidades entre:

* `client`: comunicação HTTP com a API;
* `services`: abstração dos endpoints e operações;
* `tests`: cenários de teste e validações.

Essa estrutura evita duplicação de código e facilita a manutenção e expansão dos testes.

### Web Tests

Os testes Web utilizam Selenium WebDriver para automatizar as interações com o navegador e validar o fluxo de compra da aplicação SauceDemo.

## Integração Contínua

O projeto possui pipeline configurada com **GitHub Actions**.

Os testes podem ser executados automaticamente no ambiente de CI, permitindo validar alterações realizadas no projeto sem depender exclusivamente da execução local.

O workflow está disponível em:

```text
.github/workflows/
```

## Como executar

### 1. Clonar o repositório

```bash
git clone https://github.com/ditimon01/Automacao-QA-petstore-saucedemo.git
```

Entre no diretório:

```bash
cd Automacao-QA-petstore-saucedemo
```

### 2. Criar um ambiente virtual

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Executar os testes

Todos os testes:

```bash
pytest -v
```

Somente os testes de API:

```bash
pytest api_tests/ -v
```

Somente os testes Web:

```bash
pytest web_tests/ -v
```

## Objetivo do projeto

O projeto foi desenvolvido para aplicar na prática conceitos relacionados a:

* Automação de testes
* Testes de API
* Testes End-to-End
* Organização e reutilização de código
* Integração contínua
* Validação automatizada de aplicações
* Git e GitHub Actions

## Possíveis evoluções

* Expandir os cenários negativos da aplicação Web
* Gerar relatórios HTML automaticamente
* Publicar relatórios como artefatos do GitHub Actions
* Adicionar execução em múltiplos navegadores
* Adicionar execução parametrizada
* Melhorar a geração de evidências em falhas
