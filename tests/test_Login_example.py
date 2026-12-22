import pytest
#from playwright.sync_api import Page, expect
from playwright.sync_api import Page, expect

@pytest.mark.smoke
def test_web_order(page: Page):
    page.goto("http://secure.smartbearsoftware.com/samples/TestComplete11/WebOrders/Login.aspx?ReturnUrl=%2fsamples%2fTestComplete11%2fWebOrders%2fDefault.aspx")
    page.get_by_role("textbox", name="Username:").fill("Tester")
    page.get_by_role("textbox", name="Password:").fill("test")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_role("heading", name="List of All Orders")).to_be_visible()
    expect(page.get_by_role("heading", name="Web Orders")).to_be_visible()
    page.get_by_role("link", name="Logout").click()
    expect(page.get_by_role("button", name="Login")).to_be_visible()
