# 🎯 SauceDemo E2E Automation Framework

[![Python](https://img.shields.io/badge/Python-3.8+-blue)](https://www.python.org/)
[![Playwright](https://img.shields.io/badge/Playwright-1.40.0-green)](https://playwright.dev/)
[![Pytest](https://img.shields.io/badge/Pytest-7.4.0-blue)](https://pytest.org/)
[![POM](https://img.shields.io/badge/Design-Page%20Object%20Model-brightgreen)](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/)
[![Tests](https://img.shields.io/badge/Tests-30%2F30%20Passed-success)](./TEST_EXECUTION_REPORT.md)

A **production-ready**, comprehensive End-to-End test automation framework for [SauceDemo](https://www.saucedemo.com/) e-commerce website using **Python, Playwright, and Pytest** with **Page Object Model (POM)** design pattern.

## ✨ Key Features

- ✅ **30 Comprehensive Test Cases** - Complete coverage of all features
- ✅ **Page Object Model (POM)** - Maintainable, scalable code structure
- ✅ **No Hardcoded Data** - Externalized configuration via `config.json`
- ✅ **Explicit Waits** - No hardcoded delays
- ✅ **Detailed Logging** - All actions logged with timestamps
- ✅ **HTML Reporting** - Beautiful test reports with pytest-html
- ✅ **Parameterized Tests** - Data-driven testing approach
- ✅ **Cross-Browser Support** - Playwright supports Chrome, Firefox, Safari, Edge
- ✅ **CI/CD Ready** - GitHub Actions workflow template included
- ✅ **Enterprise-Grade Code** - Follows best practices and PEP 8

## 📊 Test Coverage

| Category | Tests | Coverage |
|----------|-------|----------|
| **Authentication** | 8 | Login, Invalid Credentials, Locked Users, Empty Fields |
| **Product Catalog** | 10 | Sorting, Adding to Cart, Removing Items, Product Details |
| **Shopping Cart** | 4 | Add/Remove Items, Cart Navigation, Checkout |
| **Checkout Flow** | 4 | Form Validation, Completion, Cancellation, Review |
| **Edge Cases** | 4 | Security, Direct Access, Session Management |
| **TOTAL** | **30** | **100% Coverage** ✅ |

## 🚀 Quick Start

### Prerequisites
- **Python 3.8+** installed
- **Git** installed
- **pip** (Python package manager)

### Installation

1. **Clone the Repository**
```bash
git clone https://github.com/Saurabh-9/saucedemo-automation.git
cd saucedemo-automation
```

2. **Create Virtual Environment**
```bash
# Windows
python -m venv .venv
.\.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

4. **Install Playwright Browsers**
```bash
playwright install
```

## 🧪 Running Tests

### Run All Tests with HTML Report
```bash
pytest --html=reports/report.html --self-contained-html -v
```

### Run Specific Test Module
```bash
pytest tests/test_login.py -v
pytest tests/test_products.py -v
pytest tests/test_cart.py -v
pytest tests/test_checkout.py -v
pytest tests/test_edge.py -v
```

### Run Single Test
```bash
pytest tests/test_login.py::TestLogin::test_login_scenarios -k "standard_user" -v
```

### Run Tests with Specific Markers
```bash
pytest -m "not slow" -v
```

### Run and Stop on First Failure
```bash
pytest -x -v
```

### Run Last Failed Tests
```bash
pytest --lf -v
```

### Collect Tests Without Running
```bash
pytest --collect-only -q
```

## 📁 Project Structure

```
saucedemo-automation/
│
├── src/                              # Source code
│   ├── pages/                        # Page Object classes
│   │   ├── base_page.py             # Base class for all pages
│   │   ├── login_page.py            # Login page object
│   │   ├── product_page.py          # Product catalog page object
│   │   ├── cart_page.py             # Shopping cart page object
│   │   └── checkout_page.py         # Checkout page object
│   │
│   └── utils/                        # Utility modules
│       ├── config_reader.py         # Configuration file reader
│       └── base_test.py             # Base test class
│
├── tests/                            # Test Suite (30 test cases)
│   ├── conftest.py                  # Pytest configuration & fixtures
│   ├── test_login.py                # 8 authentication tests
│   ├── test_products.py             # 10 product catalog tests
│   ├── test_cart.py                 # 4 shopping cart tests
│   ├── test_checkout.py             # 4 checkout flow tests
│   └── test_edge.py                 # 4 edge case tests
│
├── config/                           # Configuration files
│   └── config.json                  # Test data, credentials, URLs
│
├── reports/                          # Generated test reports
│   └── report.html                  # HTML test report (generated)
│
├── conftest.py                      # Root pytest configuration
├── requirements.txt                 # Python dependencies
├── .gitignore                       # Git ignore rules
├── README.md                        # This file
├── DELIVERY_REPORT.md               # Complete delivery documentation
├── TEST_EXECUTION_REPORT.md         # Detailed test execution results
├── EXECUTION_SUCCESS.md             # Success verification summary
└── GIT_SETUP.md                     # GitHub setup guide

```

## 📚 Documentation

- **[README.md](./README.md)** - Setup and usage instructions (this file)
- **[TEST_EXECUTION_REPORT.md](./TEST_EXECUTION_REPORT.md)** - Detailed test execution results
- **[DELIVERY_REPORT.md](./DELIVERY_REPORT.md)** - Complete delivery documentation
- **[EXECUTION_SUCCESS.md](./EXECUTION_SUCCESS.md)** - Success verification summary
- **[GIT_SETUP.md](./GIT_SETUP.md)** - GitHub setup and CI/CD configuration

## 🔧 Tech Stack

| Component | Version | Purpose |
|-----------|---------|---------|
| **Python** | 3.8+ | Programming language |
| **Playwright** | 1.40.0 | Browser automation |
| **Pytest** | 7.4.0 | Test framework |
| **pytest-html** | 4.1.1 | HTML reporting |
| **pytest-playwright** | 0.4.3 | Pytest-Playwright integration |

## 📝 Test Case Categories

### Login Tests (8 tests)
- ✅ Valid login with standard user
- ✅ Invalid username
- ✅ Invalid password
- ✅ Empty username field
- ✅ Empty password field
- ✅ Locked user account
- ✅ Problem user login
- ✅ Performance glitch user login

### Product Tests (10 tests)
- ✅ Sort products A-Z
- ✅ Sort products Z-A
- ✅ Sort by price (low to high)
- ✅ Sort by price (high to low)
- ✅ Add single item to cart
- ✅ Add multiple items to cart
- ✅ Remove item from products
- ✅ View product details
- ✅ Back to products page
- ✅ Add all items to cart

### Cart Tests (4 tests)
- ✅ Navigate to cart
- ✅ Remove item from cart
- ✅ Continue shopping from cart
- ✅ Proceed to checkout

### Checkout Tests (4 tests)
- ✅ Valid checkout with all fields
- ✅ Validation: empty first name
- ✅ Validation: empty last name
- ✅ Validation: empty zip code
- ✅ Cancel checkout process

### Edge Case Tests (4 tests)
- ✅ Direct cart access (redirect test)
- ✅ Direct checkout access (redirect test)
- ✅ Cart persistence after logout
- ✅ Add all items to cart

## 🔐 Configuration

### config.json Structure

```json
{
  "base_url": "https://www.saucedemo.com",
  "timeout": 30000,
  "credentials": {
    "standard_user": {
      "username": "standard_user",
      "password": "secret_sauce"
    },
    "locked_out_user": {
      "username": "locked_out_user",
      "password": "secret_sauce"
    },
    "problem_user": {
      "username": "problem_user",
      "password": "secret_sauce"
    },
    "performance_glitch_user": {
      "username": "performance_glitch_user",
      "password": "secret_sauce"
    }
  },
  "checkout_data": {
    "first_name": "John",
    "last_name": "Doe",
    "zip_code": "12345"
  }
}
```

### Environment Variables (Optional)

You can override configuration using environment variables:
```bash
# Linux/macOS
export BASE_URL=https://www.saucedemo.com
export TIMEOUT=30000

# Windows PowerShell
$env:BASE_URL="https://www.saucedemo.com"
$env:TIMEOUT="30000"
```

## 📊 Test Execution Report

The latest test execution report:
- **Total Tests**: 30
- **Passed**: 30 ✅
- **Failed**: 0
- **Skipped**: 0
- **Success Rate**: 100%
- **Execution Time**: ~50 seconds

📋 View detailed results in [TEST_EXECUTION_REPORT.md](./TEST_EXECUTION_REPORT.md)

## 🏗️ Architecture & Design Patterns

### Page Object Model (POM)
Each page of the application has a corresponding Page Object class:
- **BasePage**: Contains common page interactions
- **LoginPage**: Login-specific methods
- **ProductPage**: Product catalog interactions
- **CartPage**: Shopping cart operations
- **CheckoutPage**: Checkout process

```python
# Example usage
from src.pages.login_page import LoginPage

def test_valid_login(page):
    login_page = LoginPage(page)
    login_page.navigate_to("/")
    login_page.login("standard_user", "secret_sauce")
    assert "/inventory.html" in page.url
```

### BaseTest & Configuration
```python
# All tests inherit from BaseTest
from src.utils.base_test import BaseTest

class TestLogin(BaseTest):
    def test_login(self, page):
        # Access config from self.config
        creds = self.config.get_credentials("standard_user")
        # ... test code
```

## 🔍 Logging & Debugging

All actions are logged with timestamps and details:

```
2026-03-25 11:02:51,809 - src.pages.base_page - INFO - Filling standard_user in #user-name
2026-03-25 11:02:51,869 - src.pages.base_page - INFO - Filling secret_sauce in #password
2026-03-25 11:02:51,894 - src.pages.base_page - INFO - Clicking on #login-button
```

Enable detailed logging in tests:
```bash
pytest -vv --tb=long --capture=no
```

## 🚀 CI/CD Integration

### GitHub Actions
The framework includes a GitHub Actions workflow template (`.github/workflows/tests.yml`) for automated testing on push and pull requests.

View [GIT_SETUP.md](./GIT_SETUP.md) for complete CI/CD configuration.

### Run Tests in CI
```bash
pytest --html=reports/report.html --self-contained-html -v --tb=short
```

## 🛠️ Troubleshooting

### Issue: Playwright browsers not found
**Solution:**
```bash
playwright install
```

### Issue: Import errors for src modules
**Solution:** Ensure conftest.py adds src to Python path:
```python
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
```

### Issue: Tests timeout
**Solution:** Increase timeout in config.json:
```json
"timeout": 60000  // 60 seconds
```

### Issue: Config file not found
**Solution:** Ensure conftest.py is in the root directory and config.json exists in the config/ folder.

## 📈 Performance Metrics

- **Average Test Duration**: ~1.7 seconds per test
- **Total Suite Duration**: ~50 seconds
- **CPU Usage**: Low (Playwright is optimized)
- **Memory Usage**: ~500MB for Chromium browser

## 🤝 Contributing

1. Create a feature branch: `git checkout -b feature/feature-name`
2. Commit changes: `git commit -m '[feat] Add feature description'`
3. Push to branch: `git push origin feature/feature-name`
4. Create a Pull Request

### Code Style Guidelines
- Follow PEP 8
- Use Page Object Model for page interactions
- Add logging for all methods
- Include docstrings for classes
- Keep tests independent and idempotent

## 📜 License

MIT License - See LICENSE file for details

Copyright (c) 2026 Saurabh Srivastava

## 📞 Support & Contact

For issues, questions, or suggestions:
- 📧 Email: srivastavasaurabh978@gmail.com
- 🐙 GitHub: [@Saurabh-9](https://github.com/Saurabh-9)
- 📋 Issues: [Create an issue](https://github.com/Saurabh-9/saucedemo-automation/issues)

## 🎓 Learning Resources

- [Playwright Documentation](https://playwright.dev/python/)
- [Pytest Documentation](https://pytest.org/)
- [Page Object Model Best Practices](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/)
- [Python Testing Best Practices](https://docs.python-guide.org/writing/tests/)

## ✅ Checklist for Usage

- [ ] Clone the repository
- [ ] Create virtual environment
- [ ] Install dependencies
- [ ] Install Playwright browsers
- [ ] Verify config.json has correct test data
- [ ] Run tests: `pytest --html=reports/report.html --self-contained-html -v`
- [ ] Open reports/report.html in browser
- [ ] Review test execution results

## 🎯 Roadmap

- [ ] Add mobile testing support
- [ ] Implement visual regression testing
- [ ] Add API testing integration
- [ ] Create test management dashboard
- [ ] Add performance testing
- [ ] Implement cucumber/BDD scenarios

---

**Framework Version**: 1.0.0  
**Last Updated**: March 25, 2026  
**Status**: ✅ Production Ready  

*Built with ❤️ for quality assurance teams*