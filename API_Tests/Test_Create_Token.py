import pytest
from playwright.sync_api import Playwright

def test_login_existing_user(playwright: Playwright):
    request_context = playwright.request.new_context()
    response = request_context.post("https://practice.expandtesting.com/notes/api/users/login",
        data={
            "email": "testing@abc.com",
            "password": "pass1234"
        }
    )

    # Verify status code
    assert response.status == 200

    # Parse JSON response
    response_body = response.json()
    assert "token" in response_body["data"]

    token = response_body["data"]["token"]
    print(f"Token: {token}")

    request_context.dispose()
