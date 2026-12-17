import os

import pytest

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from pages.system_log_page import SystemLogPage
from utilities.config import Config


@pytest.mark.skipif(
    os.getenv("RUN_SYSTEM_LOG_MUTATION_TESTS") != "1",
    reason="Set RUN_SYSTEM_LOG_MUTATION_TESTS=1 to run the log deletion action.",
)
def test_system_log(page):
    Config.validate()

    login = LoginPage(page)
    dashboard = DashboardPage(page)
    system_log = SystemLogPage(page)

    login.navigate(Config.BASE_URL)
    login.login(Config.USERNAME, Config.PASSWORD)
    dashboard.verify_visible(dashboard.logout_button)
    dashboard.open_system_log()

    system_log.download_system_log()
    system_log.delete_system_log()
