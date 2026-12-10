# Python Selenium Automation Project

This project contains Python Selenium browser automation examples and Pytest test cases for the [Ndosi Simplified Automation](https://ndosisimplifiedautomation.vercel.app/) website.

The test suite uses the Page Object pattern, configuration values stored in an INI file, and Allure for test reports.

## Prerequisites

- Windows or Linux
- Python 3.10 or newer
- Google Chrome, Microsoft Edge, or Firefox
- Allure command-line tool (optional, for viewing HTML reports)

## Installation

Clone the repository and create a virtual environment:

```powershell
git clone https://github.com/Nkosikk/Python4th-5th-Group2026.git
cd Python4th-5th-Group2026

py -m venv .venv
.venv\Scripts\Activate.ps1
```

Install the required Python packages:

```powershell
python -m pip install pytest selenium allure-pytest faker
```

## Configuration

Environment and test input values are stored in `Configurations/UserInputs.ini`.

```ini
[Environment]
qa = https://ndosisimplifiedautomation.vercel.app/

[Login Details]
email = njceles@gmail.com
password = @12345678
```

Update these values before running tests. Do not commit real credentials to a shared repository.

## Running the Tests

Run the marked tests with Microsoft Edge:

```powershell
pytest -s -v -m "Nkosi" --browser edge
```

On Windows, the project also provides a batch runner:

```powershell
runTests.bat
```

The batch runner executes the tests in Edge mode.

## Allure Reports

Run the test suite and generate Allure results:

```powershell
pytest -s -v -m "Nkosi" --alluredir="allure-results" --browser edge
```

Serve the report locally:

```powershell
allure serve allure-results
```

Allure result files are ignored by Git.

## Project Structure

```text
.
|-- Basics/                 Python and Selenium learning examples
|-- Configurations/         INI configuration and package initialization
|-- Pages/                  Page Object classes
|-- tests/
|   |-- conftest.py         Pytest browser fixture and CLI options
|   `-- test_Login.py       Login test cases
|-- utils/
|   |-- config_userInput_properties.py
|   `-- generateTestData.py
|-- runTests.bat            Windows test runner
`-- README.md
```

## Browser Selection

Pass a browser name with `--browser`:

```powershell
pytest -m "Nkosi" --browser edge
```

Use `--headless` to run without a browser window:

```powershell
pytest --browser chrome --headless --alluredir=allure-results
```

GitHub Actions runs this command on an Ubuntu runner. Local runs remain headed
unless `--headless` is supplied.

# to be deleted