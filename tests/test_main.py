# tests/test_main.py - Tests for your main program
# These tests check that your functions work correctly!
from main import create_shopping_list, add_item, remove_item


def test_create_shopping_list_with_items():
    items = ["Apples", "Bread", "Milk"]
    result = create_shopping_list(items)
    assert "Apples" in result
    assert "Bread" in result
    assert "Milk" in result


def test_create_shopping_list_empty():
    result = create_shopping_list([])
    assert result == "Your list is empty!"


def test_add_item():
    items = ["Apples"]
    updated = add_item(items, "Bread")
    assert "Bread" in updated
    assert len(updated) == 2


def test_remove_item():
    items = ["Apples", "Bread", "Milk"]
    updated = remove_item(items, "Bread")
    assert "Bread" not in updated
    assert len(updated) == 2


def test_remove_item_not_in_list():
    items = ["Apples", "Milk"]
    updated = remove_item(items, "Bread")
    assert len(updated) == 2  # Nothing should be removed
