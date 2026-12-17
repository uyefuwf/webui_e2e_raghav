from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from pages.system_information_page import SystemInformationPage
from utilities.config import Config


def test_system_information(page):
    Config.validate()

    login = LoginPage(page)
    dashboard = DashboardPage(page)
    system_information = SystemInformationPage(page)

    login.navigate(Config.BASE_URL)
    login.login(Config.USERNAME, Config.PASSWORD)
    dashboard.verify_visible(dashboard.logout_button)
    dashboard.open_system_information()

    system_information.inspect_device_type()
    system_information.inspect_model()
    system_information.inspect_ip_address_mode()
    system_information.inspect_ipv4_address()
    system_information.inspect_ipv6_address_scope()
    system_information.inspect_mac_address()
    system_information.inspect_firmware_version()
    system_information.inspect_serial_number()
    system_information.inspect_web_app_version_row()
    system_information.inspect_web_app_version()
