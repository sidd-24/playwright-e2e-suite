from playwright.sync_api import expect


def test_active_filter_shows_active_todos(page_with_items):
    page_with_items.locator(".todo-list li").first.locator(".toggle").click()
    page_with_items.locator('a[href="#/active"]').click()

    expect(page_with_items.locator(".todo-list li:visible")).to_have_count(2)


def test_completed_filter_shows_completed_todos(page_with_items):
    page_with_items.locator(".todo-list li").first.locator(".toggle").click()
    page_with_items.locator('a[href="#/completed"]').click()

    expect(page_with_items.locator(".todo-list li:visible")).to_have_count(1)


def test_all_filter_shows_all_todos(page_with_items):
    page_with_items.locator(".todo-list li").first.locator(".toggle").click()
    page_with_items.locator('a[href="#/completed"]').click()
    page_with_items.locator('a[href="#/"]').click()

    expect(page_with_items.locator(".todo-list li:visible")).to_have_count(3)