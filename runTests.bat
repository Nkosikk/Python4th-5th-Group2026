
# The below is to run the project without a report
pytest -s -v -m"Nkosi" --browser edge

# The below is to run the project with a report
pytest -s -v -m"Nkosi" --alluredir="allure-results" --browser safari
pause