from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from pages.rtsp_manager_page import RtspManagerPage
from utilities.config import Config


def test_rtsp_manager(page):
    Config.validate()

    login = LoginPage(page)
    dashboard = DashboardPage(page)
    rtsp_manager = RtspManagerPage(page)

    login.navigate(Config.BASE_URL)
    login.login(Config.USERNAME, Config.PASSWORD)
    dashboard.verify_visible(dashboard.logout_button)
    dashboard.open_rtsp_manager()

    rtsp_manager.enable_rtsps()
    rtsp_manager.select_disabled_option()
    rtsp_manager.open_rtsp_tab()
