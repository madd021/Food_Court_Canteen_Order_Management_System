"""
Searching and Sorting module for Canteen Order Management.
Implements:
- Linear Search for food items and orders
- Bubble Sort for food item prices and names
- Insertion Sort for customer order records
"""


def linear_search_food_by_id(items, food_id):
    """
    Find a food item by food_id using Linear Search.
    Time Complexity: O(1) Best, O(n) Worst.
    Space Complexity: O(1).
    :param items: List of food item dictionaries.
    :param food_id: Integer food ID to search.
    :return: Food dictionary if found, else None.
    """
    for item in items:
        if item.get("food_id") == food_id or item.get("id") == food_id:
            return item
    return None


def linear_search_food_by_name(items, search_name):
    """
    Find a food item by partial or full name (case-insensitive) using Linear Search.
    :param items: List of food item dictionaries.
    :param search_name: String name keyword.
    :return: List of matching food item dictionaries.
    """
    matches = []
    target = search_name.strip().lower()
    for item in items:
        if target in item.get("name", "").lower():
            matches.append(item)
    return matches


def linear_search_order_by_id(orders, order_id):
    """
    Find a customer order by order_id using Linear Search.
    :param orders: List of order dictionaries.
    :param order_id: Integer order ID to search.
    :return: Order dictionary if found, else None.
    """
    for order in orders:
        if order.get("order_id") == order_id or order.get("id") == order_id:
            return order
    return None


def bubble_sort_food_by_price(items, ascending=True):
    """
    Sort food menu items by price using Bubble Sort.
    Compares adjacent items and swaps them if they are in the wrong order.
    Time Complexity: O(n^2) worst and average case; O(n) best case with swapped flag.
    Space Complexity: O(n) for copy, O(1) auxiliary.
    :param items: List of food item dictionaries.
    :param ascending: Boolean flag (True for ascending, False for descending).
    :return: New sorted list of food items.
    """
    result = [item.copy() for item in items]
    n = len(result)

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            condition = (
                result[j]["price"] > result[j + 1]["price"]
                if ascending
                else result[j]["price"] < result[j + 1]["price"]
            )
            if condition:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break

    return result


def bubble_sort_food_by_name(items):
    """
    Sort food menu items alphabetically by name using Bubble Sort.
    :param items: List of food item dictionaries.
    :return: New sorted list of food items.
    """
    result = [item.copy() for item in items]
    n = len(result)

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if result[j]["name"].lower() > result[j + 1]["name"].lower():
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break

    return result


def insertion_sort_orders_by_amount(orders, ascending=True):
    """
    Sort customer orders by total bill amount using Insertion Sort.
    Builds the sorted array one item at a time by inserting into proper position.
    Time Complexity: O(n) Best case (already sorted), O(n^2) Worst case.
    Space Complexity: O(n) for copy, O(1) auxiliary.
    :param orders: List of order dictionaries.
    :param ascending: Boolean flag (True for lowest-to-highest, False for highest-to-lowest).
    :return: New sorted list of orders.
    """
    result = [order.copy() for order in orders]
    n = len(result)

    for i in range(1, n):
        key = result[i]
        j = i - 1

        if ascending:
            while j >= 0 and result[j]["total_amount"] > key["total_amount"]:
                result[j + 1] = result[j]
                j -= 1
        else:
            while j >= 0 and result[j]["total_amount"] < key["total_amount"]:
                result[j + 1] = result[j]
                j -= 1

        result[j + 1] = key

    return result


def insertion_sort_orders_by_id(orders):
    """
    Sort customer orders numerically by order_id using Insertion Sort.
    :param orders: List of order dictionaries.
    :return: New sorted list of orders.
    """
    result = [order.copy() for order in orders]
    n = len(result)

    for i in range(1, n):
        key = result[i]
        j = i - 1

        while j >= 0 and result[j]["order_id"] > key["order_id"]:
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = key

    return result
