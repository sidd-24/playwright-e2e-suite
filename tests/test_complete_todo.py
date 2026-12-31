from playwright.sync_api import expect

def test_complete_a_todo(page_with_items):
    page_with_items.locator(".todo-list li").first.locator(".toggle").click()
    expect(page_with_items.locator(".todo-list li.completed")).to_have_text(["Buy groceries"])

def test_completed_count_updates(page_with_items):
    page_with_items.locator(".todo-list li").first.locator(".toggle").click()
    expect(page_with_items.locator(".todo-count")).to_contain_text("2 items left")

def test_mark_all_as_complete(page_with_items):
    page_with_items.get_by_text("Mark all as complete").click()
    expect(page_with_items.locator(".todo-list li.completed")).to_have_count(3)
    expect(page_with_items.locator(".todo-count")).to_contain_text("0 items left")
