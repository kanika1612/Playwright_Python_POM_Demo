import pytest
from playwright.sync_api import Page, expect


@pytest.mark.smoke
def test_web_order_login(page: Page) -> None:
    page.goto(
        "http://secure.smartbearsoftware.com/samples/TestComplete11/"
        "WebOrders/Login.aspx?ReturnUrl=%2fsamples%2fTestComplete11%"
        "2fWebOrders%2fDefault.aspx"
    )

    page.get_by_role("textbox", name="Username:", exact=True).fill("Tester")
    page.get_by_role("textbox", name="Password:", exact=True).fill("test")
    page.get_by_role("button", name="Login", exact=True).click()

    expect(page.get_by_role("heading", name="Web Orders", exact=True)).to_be_visible()
    expect(
        page.get_by_role("heading", name="List of All Orders", exact=True)
    ).to_be_visible()