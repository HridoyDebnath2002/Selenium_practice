# Selenium Python Automation

Browser automation for Sauce Demo using Selenium, pytest and Page Object Model.

## Setup
Install Python 3.10+ and Chrome or Firefox. Selenium Manager resolves browser drivers where network access is available.

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest --headless
```

## Run tests

```bash
python -m pytest -m smoke --headless
python -m pytest --browser firefox --headless
python -m pytest --headless --html=reports/report.html --self-contained-html
```

## Structure
- `pages/`: reusable page objects and explicit waits
- `tests/`: login and cart scenarios
- `conftest.py`: browser setup and teardown
- `pytest.ini`: smoke and regression markers

## Coverage
Six initial test instances: successful login, four negative login scenarios and adding a product to the cart. Public demo credentials are used only for Sauce Demo. Use only authorized environments; BASE_URL can configure a compatible demo instance.

## Status
Initial framework implementation. Browser execution and CI verification are pending; no passing results are claimed.
