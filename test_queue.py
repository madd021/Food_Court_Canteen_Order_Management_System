"""
Unit and functional test for OrderQueue (FIFO - First In First Out).
Tests kitchen preparation queue operations.
Student: PATEL MADHAV VAIBHAVKUMAR (ADT26COMM0727)
"""

from data.sample_data import initial_orders
from structure.queue import OrderQueue


def run_tests():
    print("=" * 65)
    print("            TESTING ORDER QUEUE (FIFO)")
    print("=" * 65)

    # 1. Initialize empty queue
    kitchen_queue = OrderQueue()
    assert kitchen_queue.is_empty() is True, "New queue must be empty"
    assert kitchen_queue.size() == 0, "Initial size must be 0"

    # 2. Safety on empty queue
    print("\n1. Testing safety on empty queue dequeue & peek:")
    assert kitchen_queue.dequeue() is None, "Dequeueing empty queue should return None"
    assert kitchen_queue.peek() is None, "Peeking empty queue should return None"

    # 3. Enqueue orders
    print("\n2. Enqueueing 3 orders into kitchen queue:")
    kitchen_queue.enqueue(initial_orders[0])  # Order #501 (Madhav)
    kitchen_queue.enqueue(initial_orders[1])  # Order #502 (Aarav)
    kitchen_queue.enqueue(initial_orders[2])  # Order #503 (Diya)

    assert kitchen_queue.size() == 3, "Queue size should be 3"
    assert kitchen_queue.is_empty() is False, "Queue should not be empty"

    # 4. Display queue
    print("\n3. Orders waiting in kitchen queue (Front to Rear):")
    kitchen_queue.display()

    # 5. Peek front order
    print("\n4. Viewing next order to be served (Peek):")
    next_order = kitchen_queue.peek()
    print("Next order:", next_order["order_id"], "-", next_order["customer_name"])
    assert next_order["order_id"] == 501, "First enqueued order (#501) must be at front"
    assert kitchen_queue.size() == 3, "Peek must not modify queue size"

    # 6. Dequeue first order (FIFO)
    print("\n5. Serving first order in line (Dequeue):")
    served = kitchen_queue.dequeue()
    print("Served order:", served["order_id"], "-", served["customer_name"])
    assert served["order_id"] == 501, "FIFO requires order #501 to be served first"
    assert kitchen_queue.size() == 2, "Size must be 2 after 1 dequeue"

    # 7. Dequeue second order
    served2 = kitchen_queue.dequeue()
    assert served2["order_id"] == 502, "Next served must be order #502"

    # 8. Remaining queue check
    print("\n6. Queue after serving 2 orders:")
    kitchen_queue.display()
    assert kitchen_queue.peek()["order_id"] == 503, "Remaining front order must be #503"

    print("\n" + "=" * 65)
    print("       ALL ORDER QUEUE TESTS PASSED SUCCESSFULLY! (6/6)")
    print("=" * 65)


if __name__ == "__main__":
    run_tests()
