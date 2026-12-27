import re

from playwright.sync_api import Page, expect


def test_homepage_loads(page: Page) -> None:
    page.goto("https://practicesoftwaretesting.com")
    expect(page).to_have_title(re.compile('Practice Software Testing'))
    expect(page.locator('[data-test="product-name"]').first).to_be_visible()


def test_contact_page_navigation(page: Page) -> None:
    page.goto("https://practicesoftwaretesting.com")
    page.get_by_role("link", name="Contact").click()
    expect(page).to_have_url(re.compile('/contact'))
    expect(page.get_by_role("heading", name="Contact")).to_be_visible()


def test_signin_page_navigation(page: Page) -> None:
    page.goto("https://practicesoftwaretesting.com")
    page.get_by_role("link", name="Sign in").click()
    expect(page).to_have_url(re.compile('/auth/login'))
    expect(page.get_by_role("heading", name="Login")).to_be_visible()

