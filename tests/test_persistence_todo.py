from playwright.sync_api import expect


def test_todos_persist_after_page_reload(page_with_items):
    page_with_items.locator(".todo-list li").first.locator(".toggle").click()

    page_with_items.reload()

    expect(page_with_items.locator(".todo-list li")).to_have_text(
        ["Buy groceries", "Walk the dog", "Read a book"]
    )
    expect(page_with_items.locator(".todo-list li.completed")).to_have_text(["Buy groceries"])
