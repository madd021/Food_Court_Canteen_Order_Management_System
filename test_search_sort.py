"""
Unit and functional test for Searching and Sorting algorithms.
Tests:
- Linear Search for food items and orders
- Bubble Sort for food prices and names
- Insertion Sort for customer orders
Student: PATEL MADHAV VAIBHAVKUMAR (ADT26COMM0727)
"""

from data.sample_data import menu_items, initial_orders
from canteen.search_sort import (
    linear_search_food_by_id,
    linear_search_food_by_name,
    linear_search_order_by_id,
    bubble_sort_food_by_price,
    bubble_sort_food_by_name,
    insertion_sort_orders_by_amount,
    insertion_sort_orders_by_id
)


def run_tests():
    print("=" * 65)
    print("         TESTING SEARCHING & SORTING ALGORITHMS")
    print("=" * 65)

    # 1. Linear Search - Food by ID
    print("\n1. LINEAR SEARCH: Food by ID 103 (Cold Coffee)")
    food = linear_search_food_by_id(menu_items, 103)
    print("Result:", food)
    assert food is not None and food["food_id"] == 103, "Food ID 103 must be found"

    print("\n2. LINEAR SEARCH: Missing Food ID 999")
    missing_food = linear_search_food_by_id(menu_items, 999)
    print("Result:", missing_food)
    assert missing_food is None, "Food ID 999 should return None"

    # 3. Linear Search - Food by Name keyword
    print("\n3. LINEAR SEARCH: Food by Name Keyword 'Pizza'")
    matches = linear_search_food_by_name(menu_items, "Pizza")
    print(f"Matches found ({len(matches)}):", [m["name"] for m in matches])
    assert len(matches) >= 1, "At least one pizza item should match"

    # 4. Linear Search - Order by ID
    print("\n4. LINEAR SEARCH: Order by ID 502")
    order = linear_search_order_by_id(initial_orders, 502)
    print("Result:", order.get("customer_name") if order else None)
    assert order is not None and order["order_id"] == 502, "Order ID 502 must be found"

    # 5. Bubble Sort - Food by Price (Ascending)
    print("\n5. BUBBLE SORT: Food Menu by Price (Low to High)")
    sorted_price_asc = bubble_sort_food_by_price(menu_items, ascending=True)
    for itm in sorted_price_asc:
        print(f"  Rs. {itm['price']:<6.2f} - {itm['name']}")
    prices_asc = [itm["price"] for itm in sorted_price_asc]
    assert prices_asc == sorted(prices_asc), "Prices must be monotonically increasing"

    # 6. Bubble Sort - Food by Price (Descending)
    print("\n6. BUBBLE SORT: Food Menu by Price (High to Low)")
    sorted_price_desc = bubble_sort_food_by_price(menu_items, ascending=False)
    for itm in sorted_price_desc[:3]:
        print(f"  Rs. {itm['price']:<6.2f} - {itm['name']}")
    prices_desc = [itm["price"] for itm in sorted_price_desc]
    assert prices_desc == sorted(prices_desc, reverse=True), "Prices must be monotonically decreasing"

    # 7. Insertion Sort - Orders by Total Bill Amount (Ascending)
    print("\n7. INSERTION SORT: Customer Orders by Bill Amount (Low to High)")
    sorted_orders = insertion_sort_orders_by_amount(initial_orders, ascending=True)
    for o in sorted_orders:
        print(f"  Order #{o['order_id']} | {o['customer_name']:<18} | Rs. {o['total_amount']:.2f}")
    amounts = [o["total_amount"] for o in sorted_orders]
    assert amounts == sorted(amounts), "Order amounts must be sorted ascending"

    # 8. Insertion Sort - Orders by Total Bill Amount (Descending)
    print("\n8. INSERTION SORT: Customer Orders by Bill Amount (High to Low)")
    sorted_orders_desc = insertion_sort_orders_by_amount(initial_orders, ascending=False)
    amounts_desc = [o["total_amount"] for o in sorted_orders_desc]
    assert amounts_desc == sorted(amounts_desc, reverse=True), "Order amounts must be sorted descending"

    print("\n" + "=" * 65)
    print("   ALL SEARCHING & SORTING TESTS PASSED SUCCESSFULLY! (8/8)")
    print("=" * 65)


if __name__ == "__main__":
    run_tests()
