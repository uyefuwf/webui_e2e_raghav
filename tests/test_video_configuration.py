from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from pages.video_configuration_page import VideoConfigurationPage
from utilities.config import Config


def test_video_configuration(page):
    Config.validate()

    login = LoginPage(page)
    dashboard = DashboardPage(page)
    video_configuration = VideoConfigurationPage(page)

    login.navigate(Config.BASE_URL)
    login.login(Config.USERNAME, Config.PASSWORD)
    dashboard.verify_visible(dashboard.logout_button)
    dashboard.open_video_configuration()
    video_configuration.open_tab()

    video_configuration.configure_rtsp()
    video_configuration.configure_webui()
