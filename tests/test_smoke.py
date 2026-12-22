import re
from playwright.sync_api import Page, expect


def test_homepage_loads(page: Page) -> None:
    page.goto("https://practicesoftwaretesting.com")
    expect(page).to_have_title(re.compile("Practice Software Testing"))
    expect(page.locator(".card").first).to_be_visible()
