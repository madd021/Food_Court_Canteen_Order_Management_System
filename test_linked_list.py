"""
Unit and functional test for OrderLinkedList (Singly Linked List).
Tests active order chain management, pointer updates, insertions, deletions, and lookups.
Student: PATEL MADHAV VAIBHAVKUMAR (ADT26COMM0727)
"""

from data.sample_data import initial_orders
from structure.linked_list import OrderLinkedList


def run_tests():
    print("=" * 65)
    print("           TESTING ACTIVE ORDERS SINGLY LINKED LIST")
    print("=" * 65)

    # 1. Initialize empty linked list
    order_list = OrderLinkedList()
    assert order_list.is_empty() is True, "Linked list should initially be empty"
    assert order_list.count() == 0, "Initial count should be 0"

    # 2. Test empty list operations safety
    print("\n1. Testing safety on empty list operations:")
    order_list.display_orders()
    assert order_list.search_order(501) is None, "Searching empty list should return None"
    assert order_list.delete_order(501) is False, "Deleting from empty list should return False"

    # 3. Add orders to linked list
    print("\n2. Adding 4 orders into Linked List:")
    for order in initial_orders:
        order_list.add_order(order)

    assert order_list.count() == 4, "Count should be 4"
    assert order_list.is_empty() is False, "List should not be empty"

    # 4. Display orders
    print("\n3. Displaying all active orders:")
    order_list.display_orders()

    # 5. Search order by ID
    print("\n4. Searching for Order #503:")
    res = order_list.search_order(503)
    print("Found Order:", res)
    assert res is not None and res["order_id"] == 503, "Order #503 must be found"

    print("\n5. Searching for missing Order #999:")
    res_missing = order_list.search_order(999)
    print("Found Order:", res_missing)
    assert res_missing is None, "Order #999 should not be found"

    # 6. Update order status
    print("\n6. Updating Order #502 status to 'Completed':")
    updated = order_list.update_status(502, "Completed")
    assert updated is True, "Status update should succeed"
    assert order_list.search_order(502)["status"] == "Completed", "Status should be 'Completed'"

    # 7. Delete middle order node (Order #503)
    print("\n7. Deleting middle node (Order #503):")
    del_middle = order_list.delete_order(503)
    assert del_middle is True, "Deletion of middle node should succeed"
    assert order_list.search_order(503) is None, "Order #503 must no longer exist"
    assert order_list.count() == 3, "Count should decrease to 3"

    # 8. Delete head order node (Order #501)
    print("\n8. Deleting head node (Order #501):")
    del_head = order_list.delete_order(501)
    assert del_head is True, "Deletion of head node should succeed"
    assert order_list.search_order(501) is None, "Order #501 must no longer exist"
    assert order_list.count() == 2, "Count should decrease to 2"

    # 9. Display remaining orders
    print("\n9. Active orders after deletions:")
    order_list.display_orders()

    print("\n" + "=" * 65)
    print("     ALL LINKED LIST TESTS PASSED SUCCESSFULLY! (7/7)")
    print("=" * 65)


if __name__ == "__main__":
    run_tests()
