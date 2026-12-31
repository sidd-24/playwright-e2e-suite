from playwright.sync_api import expect


def test_edit_a_todo(page_with_items):
    todo_item = page_with_items.locator(".todo-list li").first

    todo_item.locator("label").dblclick()
    todo_item.locator(".edit").fill("Buy groceries and milk")
    todo_item.locator(".edit").press("Enter")

    expect(page_with_items.locator(".todo-list li")).to_have_text(
        ["Buy groceries and milk", "Walk the dog", "Read a book"]
    )


def test_escape_cancels_an_edit(page_with_items):
    todo_item = page_with_items.locator(".todo-list li").first

    todo_item.locator("label").dblclick()
    todo_item.locator(".edit").fill("Something else")
    todo_item.locator(".edit").press("Escape")

    expect(page_with_items.locator(".todo-list li")).to_have_text(
        ["Buy groceries", "Walk the dog", "Read a book"]
    )
