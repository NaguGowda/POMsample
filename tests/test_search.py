
from playwright.sync_api import Page, expect, Playwright
from models.search import SearchPage


def test_search(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=True, args=['--no-sandbox','--start-maximized'])
    context = browser.new_context(no_viewport=True)
    page = context.new_page()

    # Initialize the Page Object with the injected Playwright 'page' fixture
    search_page = SearchPage(page)

    # Example test steps
    search_page.navigate()
    search_page.search("Playwright Python")

    expect(page).to_have_title("Playwright Python - Search")
