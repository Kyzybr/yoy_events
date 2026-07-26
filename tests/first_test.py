import time
from playwright.sync_api import Page, expect
from faker import Faker



def test_open_home_page(page: Page):
    page.goto("https://test.yoy.events")
    expect(page.locator('a[href="/me"]')).to_be_visible()


def test_login_me(page: Page, context):
    login_user_me(page, context, email="eustoma090+1@gmail.com", otp="000000")
    time.sleep(2)


def test_login_events(page: Page, context):
    login_user_event(page, context, email="eustoma090+1@gmail.com", otp="000000")
    time.sleep(2)


def test_log_out(page: Page, context):
    login_user_me(page, context, email="eustoma090+1@gmail.com", otp="000000")
    log_out(page)
    time.sleep(2)


def test_login_without_email(page: Page):
    page.goto("https://test.yoy.events")
    page.locator('a[href="/me"]').click()
    page.get_by_test_id("signin-otp-submit").click()

    expect(page.get_by_test_id("signin-email-error")).to_be_visible()
    time.sleep(2)


def test_create_new_community(page: Page, context):
    login_user_me(page, context, email="eustoma090+1@gmail.com", otp="000000")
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


def login_user_me(page: Page, context, email: str, otp: str):
    context.set_extra_http_headers({
        "x-yoy-test-secret": "000000"
    })
    page.goto("https://test.yoy.events/signin")
    page.get_by_test_id("signin-email-input").fill(email)
    page.get_by_test_id("signin-otp-submit").click()
    page.get_by_test_id("signin-code-input").fill(otp)
    page.get_by_test_id("signin-code-submit").click()

    expect(page.locator('a[href="/me"]')).to_be_visible()


def login_user_event(page: Page, context, email: str, otp: str):
    context.set_extra_http_headers({
        "x-yoy-test-secret": "000000",
    })
    page.goto("https://test.yoy.events/events")
    page.locator("a.inline-flex.items-center.justify-center.h-9.rounded-full").click()
    page.get_by_test_id("signin-email-input").fill(email)
    page.get_by_test_id("signin-otp-submit").click()
    page.get_by_test_id("signin-code-input").fill(otp)
    page.get_by_test_id("signin-code-submit").click()

    expect(page.locator('a[href="/me"]')).to_be_visible()
