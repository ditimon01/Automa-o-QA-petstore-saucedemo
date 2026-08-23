# Petstore API Test Automation

[Português](README.md) | [English](README.en.md)

Automated REST API testing project developed for the **Swagger Petstore API** using Python, Pytest and Requests.

The project covers positive and negative scenarios for the main API resources and includes continuous integration with GitHub Actions and automatic HTML test reports.

## Overview

The test suite currently covers the following API resources:

- Pet
- Store
- User

The project contains **34 automated tests** covering CRUD operations, authentication flows, resource lifecycle validation and invalid request scenarios.

The main goal is to apply and demonstrate API test automation practices, code organization, component reuse and continuous integration.

## Technologies

- Python 3.11
- Pytest
- Requests
- Pytest HTML
- python-dotenv
- GitHub Actions

## Project Structure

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

## Architecture

The project separates HTTP communication, API operations and test scenarios into independent layers.

### Client

Location:

```text
api_tests/client/api_client.py
```

Responsible for HTTP communication with the API.

It centralizes common operations such as:

- GET
- POST
- PUT
- DELETE
- Request timeout configuration
- Base URL management

This approach avoids duplicating HTTP configuration across different tests.

### Services

Location:

```text
api_tests/services/
```

The service layer provides reusable methods for interacting with the different Petstore resources.

Available operations include:

- Creating and retrieving pets
- Updating and deleting pets
- Finding pets by status
- Creating and retrieving store orders
- Deleting orders
- Retrieving store inventory
- Creating users
- User login and logout
- Updating and deleting users

This keeps endpoint implementation details separated from the test scenarios.

### Tests

Location:

```text
api_tests/tests/
```

Contains the automated test scenarios and their validations.

The suite includes successful operations as well as scenarios involving invalid data, nonexistent resources and expected API behavior.

## Test Coverage

### Pet

Pet tests include:

- Create pet
- Retrieve pet by ID
- Update pet
- Delete pet
- Retrieve deleted pet
- Find pets by status
- Invalid pet ID
- Nonexistent pet
- Delete nonexistent pet
- Invalid payload
- Invalid status

### Store

Store tests include:

- Create order
- Retrieve order by ID
- Delete order
- Retrieve deleted order
- Retrieve inventory
- Invalid order ID
- Nonexistent order
- Invalid order payload

### User

User tests include:

- Create user
- Create multiple users
- Retrieve user
- Login
- Logout
- Update user
- Delete user
- Delete nonexistent user
- Retrieve nonexistent user
- Login with nonexistent user
- Login with incorrect password
- Update nonexistent user
- Update user with invalid data
- Create user with invalid payload

## Environment Setup

Clone the repository:

```bash
git clone https://github.com/ditimon01/petstore-api-test-automation.git
```

Enter the project directory:

```bash
cd petstore-api-test-automation
```

### Create a virtual environment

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

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```env
BASE_URL=https://petstore.swagger.io/v2
```

The `.env` file is included in `.gitignore` and should not be committed.

## Running the Tests

Run the entire test suite:

```bash
python -m pytest api_tests/ -v
```

### Pet Tests

```bash
python -m pytest api_tests/tests/test_pets.py -v
```

### Store Tests

```bash
python -m pytest api_tests/tests/test_store.py -v
```

### User Tests

```bash
python -m pytest api_tests/tests/test_user.py -v
```

## HTML Report

To execute the tests and generate an HTML report:

```bash
python -m pytest api_tests/ -v --html=report.html --self-contained-html
```

The report will be generated in the project root:

```text
report.html
```

## Continuous Integration

The project uses **GitHub Actions** to automatically execute the test suite.

The pipeline runs on pushes and pull requests targeting the `main` branch.

The CI process includes:

1. Repository checkout
2. Python environment setup
3. Dependency installation
4. Automated test execution
5. HTML report generation
6. Test report upload as a GitHub Actions artifact

The API base URL used by the test suite is configured through a GitHub Secret.

## Current Status

The project currently contains:

```text
34 automated tests
3 API resources covered
Positive and negative scenarios
Automated GitHub Actions execution
HTML test reports
```

## Future Improvements

Possible future improvements include:

- Test parametrization
- Fixtures for reusable test data
- More robust test data generation
- Stricter validation of expected HTTP status codes
- JSON Schema validation
- API contract validation
- Improved logging
- Code quality checks in CI
- Parallel test execution
- Additional edge-case scenarios
