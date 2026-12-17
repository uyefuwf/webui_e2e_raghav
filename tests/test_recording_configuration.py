from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from pages.recording_configuration_page import RecordingConfigurationPage
from utilities.config import Config


def test_recording_configuration(page):
    Config.validate()

    login = LoginPage(page)
    dashboard = DashboardPage(page)
    recording_configuration = RecordingConfigurationPage(page)

    login.navigate(Config.BASE_URL)
    login.login(Config.USERNAME, Config.PASSWORD)
    dashboard.verify_visible(dashboard.logout_button)
    dashboard.open_recording_configuration()
    recording_configuration.open_tab()

    recording_configuration.configure_high_resolution()
    recording_configuration.configure_low_resolution()
