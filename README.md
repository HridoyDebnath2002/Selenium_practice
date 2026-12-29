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
Thirteen test instances: five login scenarios, three cart scenarios, four sorting scenarios and one checkout scenario. Public demo credentials are used only for Sauce Demo. Use only authorized environments; BASE_URL can configure a compatible demo instance.

## Status
Browser execution and CI verification are pending; no passing results are claimed.

## Test data and evidence
Public demo user and synthetic checkout data are stored in `test_data/users.json`. Failed test calls attempt to capture screenshots in `reports/screenshots/`. Run with `--log-file=reports/test.log --log-file-level=INFO` to save browser lifecycle logs. Create the reports directory first.

## Continuous integration
The GitHub Actions workflow runs Chrome and Firefox on pull requests and manual dispatch, uploading reports and screenshots as artifacts. Check the Actions tab for actual results.
