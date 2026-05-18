# Playwright Python Automation

Simple UI and API automation testing project built with Playwright, Python, and Pytest.

---

# Technologies

- Python
- Playwright
- Pytest
- Requests
- Pytest HTML Report

---

# Project Structure

```text
playwright-python-automation/

├── tests/
├── reports/
├── screenshots/
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

# Test Scenarios

## UI Tests

- Login test
- Add to cart test
- Logout test

## API Test

- GET request validation

---

# Features

- Browser automation
- API testing
- HTML reports
- Screenshot capture on failure

---

# Setup

Create virtual environment:

```powershell
python -m venv venv
```

Activate environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Playwright browsers:

```bash
playwright install
```

---

# Run Tests

Run all tests:

```bash
pytest
```

Run with verbose output:

```bash
pytest -v
```

---

# Reports

HTML report is generated inside:

```text
reports/report.html
```

Failed test screenshots are saved inside:

```text
screenshots/
```

---

# Test Websites

UI Testing:
- https://www.saucedemo.com/

API Testing:
- https://jsonplaceholder.typicode.com/

---

# Author

Imran Chowdhury