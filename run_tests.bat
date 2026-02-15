@echo off
REM Updated batch file with dependency checks

set REPORTS_DIR=.\reports
set ALLURE_RESULTS=%REPORTS_DIR%\allure-results
set ALLURE_REPORT=%REPORTS_DIR%\allure-report

REM Activate virtual environment if exists
if exist "venv\Scripts\activate" call venv\Scripts\activate

REM Create directories
if not exist "%ALLURE_RESULTS%" mkdir "%ALLURE_RESULTS%"
if not exist "%ALLURE_REPORT%" mkdir "%ALLURE_REPORT%"

REM Run tests
echo 🚀 Running pytest with Allure...
pytest -v --alluredir="%ALLURE_RESULTS%" --clean-alluredir

REM Generate report even if tests fail
echo 📊 Generating Allure report...
allure generate "%ALLURE_RESULTS%" --clean -o "%ALLURE_REPORT%"

pause