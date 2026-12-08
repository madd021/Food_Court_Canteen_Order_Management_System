"""
Unit and functional test for Canteen operations.
Tests food menu management and customer order creation.
Student: PATEL MADHAV VAIBHAVKUMAR (ADT26COMM0727)
"""

from data.sample_data import menu_items, initial_orders
from canteen.canteen_functions import (
    display_menu,
    find_food_by_id,
    add_food_item,
    update_food_item,
    delete_food_item,
    create_order,
    display_order_details,
    display_all_orders
)


def run_tests():
    print("=" * 65)
    print("        TESTING CANTEEN FUNCTIONS & ORDER MANAGEMENT")
    print("=" * 65)

    # 1. Display initial menu
    print("\n1. Displaying Initial Food Menu:")
    display_menu(menu_items)

    # 2. Find food by ID
    print("\n2. Finding Food Item with ID 102:")
    food = find_food_by_id(102, menu_items)
    print("Found:", food)
    assert food is not None, "Food ID 102 should be found"
    assert food["name"] == "Paneer Tikka Pizza", "Expected Paneer Tikka Pizza"

    # 3. Add new food item
    print("\n3. Adding New Food Item ('Chole Bhature'):")
    new_item = add_food_item("Chole Bhature", "North Indian", 110.0, "Meals Counter", menu_items)
    print("Added item record:", new_item)
    assert new_item is not None, "New item should be successfully added"
    assert new_item["price"] == 110.0, "Expected price 110.0"

    # 4. Validation tests on adding
    print("\n4. Testing Input Validation on Food Addition:")
    invalid_empty = add_food_item("", "Snacks", 50.0, "Snack Counter", menu_items)
    assert invalid_empty is None, "Empty name should be rejected"

    invalid_price = add_food_item("Ice Tea", "Beverages", -25.0, "Beverage Counter", menu_items)
    assert invalid_price is None, "Negative price should be rejected"

    # 5. Update food item
    print("\n5. Updating Food Item Price:")
    updated = update_food_item(new_item["food_id"], price=125.0, items=menu_items)
    assert updated["price"] == 125.0, "Price should be updated to 125.0"
    print("Updated item:", updated)

    # 6. Delete food item
    print(f"\n6. Deleting Food Item ID {new_item['food_id']}:")
    del_result = delete_food_item(new_item["food_id"], menu_items)
    assert del_result is True, "Item should be deleted"
    assert find_food_by_id(new_item["food_id"], menu_items) is None, "Item should no longer exist"

    # 7. Customer Order Creation & Bill Calculation
    print("\n7. Creating New Customer Order:")
    order_items = [
        {"food_id": 101, "name": "Veg Cheese Burger", "quantity": 2, "price": 80.0},
        {"food_id": 103, "name": "Cold Coffee with Ice Cream", "quantity": 1, "price": 65.0}
    ]
    # Expected total: 2*80 + 1*65 = 160 + 65 = 225.0
    new_order = create_order("Aanya Patel", "9876501234", order_items, priority=1, orders_list=initial_orders)
    assert new_order is not None, "Order should be created successfully"
    assert new_order["total_amount"] == 225.0, f"Expected 225.0, got {new_order['total_amount']}"
    print("Created Order ID:", new_order["order_id"])

    # 8. Display order details receipt
    print("\n8. Displaying Order Bill Receipt:")
    display_order_details(new_order)

    # 9. Display all orders summary
    print("9. Displaying All Registered Orders:")
    display_all_orders(initial_orders)

    print("\n" + "=" * 65)
    print("     ALL CANTEEN FUNCTION TESTS PASSED SUCCESSFULLY! (8/8)")
    print("=" * 65)


if __name__ == "__main__":
    run_tests()
