# Python API Testing Framework

An API automation testing project built using Python, Requests and Pytest.

## Project Overview

This project focuses on automating REST API testing using Python.

It uses the Requests library to send HTTP requests and Pytest to validate API responses.

The project includes automated GET requests, response validation, reusable API methods, fixtures, parametrization, and HTML test reports.

## Technologies Used

- Python
- Requests
- Pytest
- pytest-html
- JSON
- Git and GitHub

## Project Structure

```text
API Testing/
│
├── api/
│   └── api_client.py
│
├── config/
│   └── config.py
│
├── tests/
│   └── test_users.py
│
├── reports/
│   └── report.html
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## Features

- Automated API testing using Python
- HTTP GET requests
- Reusable API client methods
- Centralized base URL configuration
- Pytest fixtures
- Test parametrization
- Response status and body validation
- HTML test reports
- Basic debugging and error investigation

## Installation

1. Clone the repository:

```bash
git clone https://github.com/nandha134/python-api-testing.git
```

2. Navigate to the project directory:

```bash
cd python-api-testing
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running Tests

Run all test cases:

```bash
python -m pytest
```

Generate an HTML report:

```bash
python -m pytest --html=reports/report.html --self-contained-html
```

## API Used

JSONPlaceholder – https://jsonplaceholder.typicode.com/

A free fake REST API used for testing and learning.

## Current Progress

- [x] API fundamentals
- [x] HTTP methods and status codes
- [x] API testing using Postman
- [x] Python Requests
- [x] Response validation and negative testing
- [x] Pytest automation
- [x] Fixtures and parametrization
- [x] Reusable API client
- [x] Configuration management
- [x] HTML reporting


Ensure the features section mentions:
- GET, POST, PUT, PATCH and DELETE.
- Positive and negative testing.
- Pytest fixtures and parametrization.
- Reusable API client.
- HTML test reports.


ANDDD im practicing api advanced ,i cant keep track of the concepts covered.so the files alone are to be updated in the repositary!
## Author
Nandha