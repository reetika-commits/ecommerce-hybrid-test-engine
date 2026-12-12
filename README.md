# E-Commerce Hybrid Test Engine

An end-to-end test automation framework built using **Python, Playwright Async API, and Pytest**. The framework combines API testing, UI automation, and hybrid API-UI validation to test e-commerce workflows using [DemoBlaze](https://www.demoblaze.com/) as the application under test.

The project focuses on building reusable automation components, validating application behaviour across different layers, and implementing maintainable asynchronous test automation.

## Project Objectives

- Build reusable API and UI automation components.
- Develop independent and maintainable test cases.
- Implement authentication and session handling.
- Combine API operations with UI-based verification.
- Monitor and intercept network requests.
- Implement request mocking and network failure handling.
- Apply clean code and separation of concerns.
- Generate test execution reports.
- Integrate automated testing into CI/CD.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Playwright Async API | Browser and API automation |
| Pytest | Test execution and test organization |
| pytest-asyncio | Asynchronous test support |
| pytest-html | HTML test reporting |
| Logging | Application and test execution logs |
| Git & GitHub | Version control |

## Project Architecture

```text
ecommerce-hybrid-test-engine/
├── api/
│   ├── auth_api.py
│   ├── product_api.py
│   └── cart_api.py
├── pages/
│   ├── homepage.py
│   ├── login.py
│   ├── product_page.py
│   └── cart_page.py
├── tests/
│   ├── api/
│   ├── ui/
│   ├── hybrid/
│   └── network/
├── utilities/
│   ├── assertions.py
│   ├── auth_helpers.py
│   └── logger.py
├── test_data/
├── reports/
├── screenshots/
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: The structure above highlights the main framework components; individual files may evolve as the project develops.*

## Implemented Features

### 1. API Testing

- Product listing and category-based product retrieval.
- User authentication through the DemoBlaze login API.
- Dynamic authentication token extraction.
- Add products to cart.
- Retrieve cart contents and product details.
- Delete individual cart entries.
- Validate HTTP response status and response data.
- Verify application state after cart operations.

### 2. UI Automation

- Asynchronous browser automation using Playwright.
- Page Object Model (POM) implementation.
- Reusable page objects and authentication helpers.
- User login and logout workflows.
- Product category selection and product detail validation.
- Add-to-cart and cart verification workflows.
- Pytest fixtures for browser, context, and page management.

### 3. Hybrid API-UI Testing

Implemented workflows that combine API operations with browser-based verification.

- **API → UI:** Add a product through the API and verify its presence in the UI cart.
- **UI → API:** Add a product through the UI and verify cart contents through the API.
- Compare product details retrieved from API responses with the UI.
- Validate cart state across API and UI interactions.

### 4. Network Monitoring and Interception

- Monitor browser requests and responses.
- Inspect API calls triggered by UI actions.
- Validate request methods, payloads, and response status.
- Capture failed network requests.
- Handle network failures using Playwright routing.
- Intercept and mock API responses.
- Validate UI behaviour using mocked product data.

### 5. Logging and Reporting

- Centralized logging utility.
- Console and file-based logging.
- HTML test reports using `pytest-html`.
- Automatic report generation through pytest configuration.
- Self-contained HTML reports with execution details and failure information.

GitHub Actions CI/CD
- Automated test execution on pushes and pull requests.
- Python 3.12 environment setup.
- Playwright Firefox installation in the CI environment.
- Headless browser execution on GitHub Actions.
- HTML test report uploaded as a workflow artifact.
Latest CI validation: 35 tests passed in 68.18 seconds.

## Setup and Installation

### Prerequisites

- Python 3.12 or compatible version.
- Git.
- Internet connection to access DemoBlaze.

### Clone the repository

```bash
git clone https://github.com/reetika-commits/ecommerce-hybrid-test-engine.git
cd ecommerce-hybrid-test-engine
```

### Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Install Playwright browsers

```bash
python -m playwright install
```

## Running Tests

Run the complete test suite:

```bash
python -m pytest -v
```

Run API tests:

```bash
python -m pytest tests/api -v
```

Run UI tests:

```bash
python -m pytest tests/ui -v
```

Run hybrid tests:

```bash
python -m pytest tests/hybrid -v
```

Run network tests:

```bash
python -m pytest tests/network -v
```

Run a specific test:

```bash
python -m pytest tests/network/test_network_monitoring.py -v
```

## Test Reporting

The framework uses `pytest-html` to generate execution reports.

HTML reporting is configured in `pytest.ini`, so reports are generated automatically when running pytest.

Example:

```bash
python -m pytest
```

Report location:

```text
reports/report.html
```

Open the generated HTML file in a browser to review test results, execution duration, and failure details.

Generated reports and runtime logs are excluded from version control.

## Application Under Test

[DemoBlaze](https://www.demoblaze.com/)

The framework uses the DemoBlaze e-commerce application to validate product browsing, authentication, cart operations, API behaviour, and UI interactions.

**Note:** DemoBlaze is an external application. Its availability, response times, and network reliability can affect test execution. Intermittent failures caused by the external application should be distinguished from framework defects.

## Project Status

| Milestone | Status |
|---|---|
| Project setup and architecture | Completed |
| API automation framework | Completed |
| UI automation and Page Object Model | Completed |
| Hybrid API-UI testing | Completed |
| Network monitoring and interception | Completed |
| Logging and HTML reporting | Completed |
| GitHub Actions CI/CD | Planned |
| Final documentation and review | In progress |

## Future Improvements

- Expand test coverage as application behaviour and requirements evolve.
- Improve handling and diagnostics of intermittent failures from the external application.
- Explore additional test reporting and analytics where useful.

## Learning Approach

This project was developed incrementally, with an emphasis on understanding asynchronous programming, framework architecture, API behaviour, browser automation, test design, and maintainable automation practices.

The goal is not just to automate test scenarios, but to understand how different testing layers work together in a real-world automation framework.