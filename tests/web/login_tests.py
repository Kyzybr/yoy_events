
from scr.web.pages.LoginPage import LoginPage
from tests.conftest import Config


def test_login_me(page, context, configs: Config):
    page = LoginPage(page)
    page.open_me_page(context,configs)
    page.is_loaded_form_login()
    page.login(configs)


def test_login_events(page, context, configs: Config):
    page = LoginPage(page)
    page.open_events_page(context, configs)
    page.click_signin_events()
    page.is_loaded_form_login()
    page.login(configs)


def test_log_out(page, context, configs: Config):
    page = LoginPage(page)
    page.open_me_page(context,configs)
    page.is_loaded_form_login()
    page.login(configs)
    page.logout()


def test_login_without_email(page, context, configs: Config):
    page = LoginPage(page)
    page.open_me_page(context,configs)
    page.is_loaded_form_login()
    page.login_without_email()


