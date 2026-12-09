from selenium import webdriver


def before_all(context):
    context.browser = context.config.userdata.get("browser", "edge").lower()


def before_scenario(context, scenario):
    if context.browser == "chrome":
        context.driver = webdriver.Chrome()
    elif context.browser == "edge":
        context.driver = webdriver.Edge()
    else:
        context.driver = webdriver.Firefox()


def after_scenario(context, scenario):
    if getattr(context, "driver", None):
        context.driver.quit()
