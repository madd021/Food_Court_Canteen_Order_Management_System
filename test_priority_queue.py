"""
Unit and functional test for OrderPriorityQueue.
Tests prioritization of VIP and Express orders over standard dining orders.
Student: PATEL MADHAV VAIBHAVKUMAR (ADT26COMM0727)
"""

from data.sample_data import initial_orders
from structure.priority_queue import OrderPriorityQueue


def run_tests():
    print("=" * 65)
    print("             TESTING ORDER PRIORITY QUEUE")
    print("=" * 65)

    # 1. Initialize empty priority queue
    pq = OrderPriorityQueue()
    assert pq.is_empty() is True, "New priority queue must be empty"
    assert pq.size() == 0, "Initial size must be 0"

    # 2. Test empty queue safety
    print("\n1. Testing safety on empty priority queue dequeue & peek:")
    assert pq.dequeue() is None, "Dequeueing empty priority queue should return None"
    assert pq.peek() is None, "Peeking empty priority queue should return None"

    # 3. Enqueue orders with different priorities
    print("\n2. Adding orders with different priority ranks:")
    # Order 501: Priority 3 (Standard)
    # Order 502: Priority 2 (Express)
    # Order 503: Priority 1 (VIP / Urgent)
    # Order 504: Priority 1 (Another VIP order, arrived second)
    pq.enqueue(initial_orders[0], priority=3)
    pq.enqueue(initial_orders[1], priority=2)
    pq.enqueue(initial_orders[2], priority=1)
    pq.enqueue(initial_orders[3], priority=1)

    assert pq.size() == 4, "Priority queue size should be 4"

    # 4. Display priority queue
    print("\n3. Displaying all orders in Priority Queue:")
    pq.display()

    # 5. Peek highest priority order
    print("\n4. Peeking at highest priority order:")
    highest = pq.peek()
    print("Peeked order:", highest["order_id"], "-", highest["customer_name"])
    assert highest["order_id"] == 503, "Priority 1 order (#503) must have highest priority"
    assert pq.size() == 4, "Peek must not remove order"

    # 6. Dequeue first VIP order (Priority 1)
    print("\n5. Serving highest priority order:")
    served1 = pq.dequeue()
    print("Served 1:", served1["order_id"], "-", served1["customer_name"])
    assert served1["order_id"] == 503, "First served must be order #503 (VIP)"

    # 7. Dequeue second VIP order (FIFO tie-breaker on equal priority)
    print("\n6. Serving second VIP order (Equal priority tie-break):")
    served2 = pq.dequeue()
    print("Served 2:", served2["order_id"], "-", served2["customer_name"])
    assert served2["order_id"] == 504, "Second served must be order #504 (Tie-break FIFO)"

    # 8. Dequeue Express order (Priority 2)
    served3 = pq.dequeue()
    assert served3["order_id"] == 502, "Third served must be order #502 (Priority 2)"

    # 9. Dequeue Standard order (Priority 3)
    served4 = pq.dequeue()
    assert served4["order_id"] == 501, "Fourth served must be order #501 (Priority 3)"
    assert pq.is_empty() is True, "Priority queue should now be empty"

    print("\n" + "=" * 65)
    print("   ALL PRIORITY QUEUE TESTS PASSED SUCCESSFULLY! (6/6)")
    print("=" * 65)


if __name__ == "__main__":
    run_tests()
