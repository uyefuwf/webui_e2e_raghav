
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utilities.config import Config


def test_valid_login(page):

    Config.validate()

    login = LoginPage(page)
    dashboard = DashboardPage(page)

    login.navigate(Config.BASE_URL)

    login.login(
        Config.USERNAME,
        Config.PASSWORD
    )

    dashboard.verify_visible(
        dashboard.logout_button
    )


def test_invalid_login(page):

    login = LoginPage(page)

    login.navigate(Config.BASE_URL)

    login.login(
        "invalid_user",
        "invalid_password"
    )

    login.verify_visible(login.sign_in)
