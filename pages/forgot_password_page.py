import re
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage  # type: ignore[import-not-found]

class ForgotPassword(LoginPage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def verify_rest_password_heading(self)-> None:
        expect(self.page.get_by_text("Reset Password", exact=True)).to_be_visible()
    
    def fill_username(self, username: str)-> None:
        self.page.get_by_role("textbox", name="Username").fill(username)

    def reset_password_button(self) -> None:
        self.page.get_by_role("button", name="Reset Password").click()
        expect.page.get_by_text("Reset password link was not sent", exact=True).to_be_visible()

    def cancel_button(self) -> None:
            self.page.get_by_role("button", name="Cancel").click()
            expect(self.page).to_have_url(re.compile(r"/auth/login"))
        
        
  