from playwright.sync_api import expect


def test_todos_persist_after_page_reload(page_with_items):
    expect(page_with_items.locator(".todo-list li")).to_have_count(3)

    page_with_items.reload()

    expect(page_with_items.locator(".todo-list li")).to_have_count(3)
    expect(page_with_items.locator(".todo-list li").first).to_contain_text(
        "Buy groceries"
    )