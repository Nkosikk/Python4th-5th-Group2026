import allure
from behave import given, then, when

from Pages.dashboardPage import DashBoardPage
from Pages.homePage import HomePage
from Pages.loginPage import LoginPage
from utils.config_userInput_properties import ReadConfigUserInput


@given("I am on the Ndosi website")
def open_website(context):
    config = ReadConfigUserInput()
    context.url = config.getURL()
    context.driver.get(context.url)
    context.driver.maximize_window()
    context.home_page = HomePage(context.driver)
    context.login_page = LoginPage(context.driver)
    context.dashboard_page = DashBoardPage(context.driver)


@when("I open the login form")
def open_login_form(context):
    context.home_page.clickLoginButton()


@when("I enter my valid credentials")
def enter_credentials(context):
    config = ReadConfigUserInput()
    context.login_page.enterEmail(config.getEmail())
    context.login_page.enterPassword(config.getPassword())
    allure.attach(
        context.driver.get_screenshot_as_png(),
        name="Login Screen",
        attachment_type=allure.attachment_type.PNG,
    )


@when("I submit the login form")
def submit_login(context):
    context.login_page.clickLoginSubmitButton()


@then("I should see the dashboard welcome message")
def verify_dashboard(context):
    context.dashboard_page.verifyWelcomeMessageIsDisplayed()
    allure.attach(
        context.driver.get_screenshot_as_png(),
        name="Login Success",
        attachment_type=allure.attachment_type.PNG,
    )
