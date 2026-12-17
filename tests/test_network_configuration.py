import os

import pytest

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from pages.network_configuration_page import NetworkConfigurationPage
from utilities.config import Config


@pytest.mark.skipif(
    os.getenv("RUN_NETWORK_MUTATION_TESTS") != "1",
    reason="Set RUN_NETWORK_MUTATION_TESTS=1 to apply network settings.",
)
def test_network_configuration(page):
    Config.validate()

    login = LoginPage(page)
    dashboard = DashboardPage(page)
    network_configuration = NetworkConfigurationPage(page)

    login.navigate(Config.BASE_URL)
    login.login(Config.USERNAME, Config.PASSWORD)
    dashboard.verify_visible(dashboard.logout_button)
    dashboard.open_network_configuration()

    network_configuration.configure_ipv4()
    network_configuration.configure_ipv6()
