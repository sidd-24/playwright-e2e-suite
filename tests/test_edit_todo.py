from playwright.sync_api import expect


def test_edit_a_todo(page_with_items):
    todo_item = page_with_items.locator(".todo-list li").first

    todo_item.locator("label").dblclick()
    todo_item.locator(".edit").fill("Buy groceries and milk")
    todo_item.locator(".edit").press("Enter")

    expect(todo_item.locator("label")).to_have_text("Buy groceries and milk")