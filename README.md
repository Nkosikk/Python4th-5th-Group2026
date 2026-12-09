# Python Selenium Automation Project

This project contains Python Selenium browser automation examples and Cucumber-style BDD scenarios for the [Ndosi Simplified Automation](https://ndosisimplifiedautomation.vercel.app/) website.

The test suite uses Behave, the Page Object pattern, configuration values stored in an INI file, and Allure for test reports.

## Prerequisites

- Windows
- Python 3.10 or newer
- Microsoft Edge or another supported Selenium browser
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
python -m pip install -r requirements.txt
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

Run the Cucumber feature with Microsoft Edge:

```powershell
behave -D browser=edge
```

Run it with Chrome:

```powershell
behave -D browser=chrome
```

On Windows, the project also provides a batch runner:

```powershell
runTests.bat
```

The batch runner executes the tests in Edge mode.

## Allure Reports

Run the feature suite and generate Allure results:

```powershell
behave -f allure_behave.formatter:AllureFormatter -o allure-results -D browser=edge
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
|-- features/
|   |-- environment.py      Behave browser setup and teardown
|   |-- login.feature       Cucumber Gherkin scenarios
|   `-- steps/
|       `-- login_steps.py  Step definitions
|-- utils/
|   |-- config_userInput_properties.py
|   `-- generateTestData.py
|-- runTests.bat            Windows test runner
`-- README.md
```

## Browser Selection

Pass a browser name with Behave userdata:

```powershell
behave -D browser=edge
```