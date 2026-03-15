# main.py - Your main program
# This is a simple list-building program to help you learn Python!


def create_shopping_list(items):
    """Takes a list of items and returns a formatted shopping list."""
    if not items:
        return "Your list is empty!"

    shopping_list = "Shopping List:\n"
    for i, item in enumerate(items, start=1):
        shopping_list += f"  {i}. {item}\n"
    return shopping_list


def add_item(items, new_item):
    """Adds a new item to the list and returns the updated list."""
    items.append(new_item)
    return items


def remove_item(items, item_to_remove):
    """Removes an item from the list if it exists."""
    if item_to_remove in items:
        items.remove(item_to_remove)
    return items


if __name__ == "__main__":
    # Start with some items
    my_list = ["Apples", "Bread", "Milk"]

    print("Welcome to your Shopping List!\n")
    print(create_shopping_list(my_list))

    # Try adding an item
    my_list = add_item(my_list, "Eggs")
    print("After adding Eggs:")
    print(create_shopping_list(my_list))

    # Try removing an item
    my_list = remove_item(my_list, "Bread")
    print("After removing Bread:")
    print(create_shopping_list(my_list))
