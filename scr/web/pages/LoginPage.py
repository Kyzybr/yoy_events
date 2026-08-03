from playwright.sync_api import Page, expect


class LoginPage:
    def __init__(self, page: Page):
        self.page = page

    def open_me_page(self, context, configs):
        context.set_extra_http_headers({
            "x-yoy-test-secret": "000000"
        })
        self.page.goto(configs.login_me_url)

    def is_loaded_form_login(self):
        expect(self.page.get_by_test_id("signin-picker-view")).to_be_visible()

    def open_events_page(self, context, configs):
        context.set_extra_http_headers({
            "x-yoy-test-secret": "000000"
        })
        self.page.goto(configs.login_events_url)


    def is_loaded_events(self):
        expect(self.page.locator("a[href*='/signin']")).to_be_visible()


    def click_signin_events(self):
        self.page.locator("a[href*='/signin']").click()


    def login(self, configs):
        self.page.get_by_test_id("signin-email-input").fill(configs.email)
        self.page.get_by_test_id("signin-otp-submit").click()
        self.page.get_by_test_id("signin-code-input").fill(configs.otp)
        self.page.get_by_test_id("signin-code-submit").click()

        expect(self.page.locator('a[href="/me"]')).to_be_visible()


    def logout(self):
        self.page.locator('a[href="/me"]').click()
        self.page.get_by_test_id("logout-btn").click()
        self.page.locator('a[href="/me"]').click()

        expect(self.page.get_by_test_id("signin-returntohint")).to_be_visible()


    def login_without_email(self):
        self.page.get_by_test_id("signin-otp-submit").click()
        expect(self.page.get_by_test_id("signin-email-error")).to_be_visible()
