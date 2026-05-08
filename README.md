# Playwright Python Automation

Simple UI and API automation testing project built using Playwright, Python, and Pytest.

This project demonstrates basic browser automation, API testing, HTML reporting, and screenshot capture for failed test cases.

---

# Technologies Used

- Python
- Playwright
- Pytest
- Requests
- Pytest HTML Report

---

# Project Structure

```text
playwright-python-automation/

│
├── tests/
│   ├── test_login.py
│   ├── test_cart.py
│   ├── test_logout.py
│   └── test_api.py
│
├── reports/
├── screenshots/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Automated Test Scenarios

## UI Automation

- Valid login test
- Add to cart functionality
- Logout functionality

## API Automation

- GET request validation using public API

---

# Features

- Browser automation with Playwright
- Pytest test execution
- HTML report generation
- Screenshot capture on failed tests
- API testing with requests library
- Simple and clean project structure

---

# Test Websites

UI Automation:

- https://www.saucedemo.com/

API Testing:

- https://jsonplaceholder.typicode.com/

---

# Setup Instructions

## Clone Repository

```bash
git clone YOUR_REPOSITORY_URL
```

---

## Navigate To Project

```bash
cd playwright-python-automation
```

---

# Create Virtual Environment

## Windows PowerShell

```powershell
python -m venv venv
```

Activate virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Install Playwright Browsers

```bash
playwright install
```

---

# Run Tests

Run all tests:

```bash
pytest
```

Run tests with verbose output:

```bash
pytest -v
```

Run a specific test file:

```bash
pytest tests/test_login.py
```

---

# HTML Report

After test execution, HTML report will be generated inside:

```text
reports/report.html
```

Open the file in browser to view test results.

---

# Screenshot Capture

If a test fails, screenshot will automatically be saved inside:

```text
screenshots/
```

---

# Example Test Coverage

### Login Test

- Open login page
- Enter credentials
- Verify successful login

### Cart Test

- Login to application
- Add product to cart
- Verify cart badge count

### Logout Test

- Login to application
- Logout from application
- Verify user is redirected

### API Test

- Send GET request
- Validate response status code
- Verify response contains data

---

# Future Improvements

- Page Object Model (POM)
- Parallel execution
- CI/CD integration
- Docker support
- Allure reporting
- Data-driven testing

---

# Author

Imran Chowdhury