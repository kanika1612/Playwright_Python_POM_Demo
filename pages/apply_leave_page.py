import re

from playwright.sync_api import Page, expect  # type: ignore[import-not-found]


class ApplyLeavePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.heading = page.get_by_role(
            "heading", name="Apply Leave", exact=True
        )
        self.leave_type = page.locator(".oxd-select-text").first
        self.leave_balance = page.locator(".oxd-input-group").filter(
            has=page.get_by_text("Leave Balance", exact=True)
        )
        self.from_date = self._field_textbox("From Date")
        self.to_date = self._field_textbox("To Date")
        self.comments = self._field_textbox("Comments")
        self.apply_button = page.get_by_role(
            "button", name="Apply", exact=True
        )
        self.required_messages = page.locator(
            ".oxd-input-field-error-message"
        )

    def _field_textbox(self, label: str):
        field_group = self.page.locator(".oxd-input-group").filter(
            has=self.page.get_by_text(label, exact=True)
        )
        return field_group.get_by_role("textbox")

    def expect_loaded(self) -> None:
        expect(self.page).to_have_url(re.compile(r"/leave/applyLeave"))
        expect(self.heading).to_be_visible()

    def select_leave_type(self, leave_type: str) -> None:
        self.leave_type.click()
        self.page.get_by_role(
            "option", name=leave_type, exact=True
        ).click()

    def fill_dates(self, from_date: str, to_date: str) -> None:
        self.from_date.fill(from_date)
        self.to_date.fill(to_date)

    def fill_comments(self, comments: str) -> None:
        self.comments.fill(comments)

    def apply(self) -> None:
        self.apply_button.click()

    def expect_required_field_errors(self) -> None:
        expect(self.required_messages).to_have_text(
            ["Required", "Required", "Required"]
        )
