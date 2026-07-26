import time

from faker import Faker
from playwright.sync_api import Page, expect


def test_open_home_page(page: Page, configs: dict):
    page.goto(configs["base_url"])
    expect(page.locator('a[href="/me"]')).to_be_visible()


def test_login_me(page: Page, context, configs: dict):
    login_user_me(page, context, configs)
    time.sleep(2)


def test_login_events(page: Page, context, configs: dict):
    login_user_event(page, context, configs)
    time.sleep(2)


def test_log_out(page: Page, context, configs: dict):
    login_user_me(page, context, configs)
    log_out(page)
    time.sleep(2)


def test_login_without_email(page: Page, configs: dict):
    page.goto(configs["login_me_url"])
    page.get_by_test_id("signin-otp-submit").click()

    expect(page.get_by_test_id("signin-email-error")).to_be_visible()
    time.sleep(2)


def test_create_new_community(page: Page, context, configs: dict):
    login_user_me(page, context, configs)
    create_new_community(page)


def log_out(page: Page):
    page.locator('a[href="/me"]').click()
    page.get_by_test_id("logout-btn").click()
    page.locator('a[href="/me"]').click()

    expect(page.get_by_test_id("signin-returntohint")).to_be_visible()


def create_new_community(page: Page):
    fake = Faker()
    community_name = fake.company()
    page.locator('a[href="/me"]').click()
    page.locator('a[href="/communities/new"]').click()
    page.get_by_test_id("community-name-input").fill(community_name)
    page.get_by_test_id("community-create-submit").click()

    expect(page.get_by_test_id("community-admin-link")).to_be_visible()
    time.sleep(2)


def login_user_me(page: Page, context, configs):
    context.set_extra_http_headers({
        "x-yoy-test-secret": "000000"
    })
    page.goto(configs["login_me_url"])
    page.get_by_test_id("signin-email-input").fill(configs["email"])
    page.get_by_test_id("signin-otp-submit").click()
    page.get_by_test_id("signin-code-input").fill(configs["otp"])
    page.get_by_test_id("signin-code-submit").click()

    expect(page.locator('a[href="/me"]')).to_be_visible()


def login_user_event(page: Page, context, configs: dict):
    context.set_extra_http_headers({
        "x-yoy-test-secret": "000000",
    })
    page.goto(configs["login_events_url"])
    page.locator("a.inline-flex.items-center.justify-center.h-9.rounded-full").click()
    page.get_by_test_id("signin-email-input").fill(configs["email"])
    page.get_by_test_id("signin-otp-submit").click()
    page.get_by_test_id("signin-code-input").fill(configs["otp"])
    page.get_by_test_id("signin-code-submit").click()

    expect(page.locator('a[href="/me"]')).to_be_visible()
