import re

import pytest
from playwright.sync_api import Page, expect

from config import LOGIN_URL, PASSWORD, USERNAME
from pages.apply_leave_page import ApplyLeavePage
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage


@pytest.fixture
def apply_leave(page: Page) -> ApplyLeavePage:
    login_page = LoginPage(page)
    dashboard_page = DashboardPage(page)

    login_page.open(LOGIN_URL)
    login_page.login(USERNAME, PASSWORD)
    dashboard_page.expect_loaded()
    dashboard_page.open_menu("Leave")
    page.get_by_role("link", name="Apply", exact=True).click()

    apply_leave_page = ApplyLeavePage(page)
    apply_leave_page.expect_loaded()
    return apply_leave_page


def test_apply_leave_form_requires_leave_type_and_dates(
    apply_leave: ApplyLeavePage,
) -> None:
    expect(apply_leave.leave_type).to_be_visible()
    expect(apply_leave.leave_balance).to_be_visible()
    expect(apply_leave.from_date).to_be_visible()
    expect(apply_leave.to_date).to_be_visible()
    expect(apply_leave.comments).to_be_visible()

    apply_leave.apply()

    apply_leave.expect_required_field_errors()
    expect(apply_leave.page).to_have_url(
        re.compile(r"/leave/applyLeave")
    )
