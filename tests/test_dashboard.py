
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utilities.config import Config


def test_dashboard_navigation(page):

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

    dashboard.open_camera_configuration()
    dashboard.open_system_information()
    dashboard.open_certificate_tab()
    dashboard.open_video_configuration()
    dashboard.open_recording_configuration()
    dashboard.open_motion_event_tab()
    dashboard.open_firmware_update()
    dashboard.open_factory_default()
    dashboard.open_rtsp_manager()
    dashboard.open_accounts()
    dashboard.open_network_configuration()
    dashboard.open_system_log()

    dashboard.logout()
