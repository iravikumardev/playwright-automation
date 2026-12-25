# Playwright UI Automation Framework

Python + Playwright + Pytest based UI automation framework.

I usually use this structure for web UI projects. Kept it simple so it's easy to extend.

## Stack

- Playwright (Python)
- Pytest
- Page Object Model
- python-dotenv for config

## Project structure

```
playwright-automation/
├── config/
│   └── settings.py          # reads from .env
├── pages/
│   ├── base_page.py         # common actions
│   ├── login_page.py
│   └── inventory_page.py
├── tests/
│   ├── conftest.py
│   ├── test_login.py
│   └── test_inventory.py
├── utils/
│   └── helpers.py
├── .env                     # local config (not committed)
├── .env.example
├── pytest.ini
└── requirements.txt
```

## Setup

```bash
# create venv (recommended)
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux/Mac

pip install -r requirements.txt

# install browser binaries
playwright install
```

## How to run

```bash
# all tests
pytest

# only smoke
pytest -m smoke

# headed mode (see the browser)
set HEADLESS=false             # Windows
# export HEADLESS=false        # Linux/Mac
pytest
```

HTML report will be generated in `reports/report.html`.

## Notes

- Using SauceDemo (https://www.saucedemo.com) as demo application
- Credentials are kept in `.env` file
- Browser type and headless mode can be controlled from `.env`
- Page objects are kept thin – just locators + actions

## What can be improved later

- Allure reports
- Parallel execution
- More pages (checkout flow etc.)
- Custom fixtures for different user roles
