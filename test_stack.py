"""
Unit and functional test for OrderStack (LIFO - Last In First Out).
Tests order action recording and undo capability.
Student: PATEL MADHAV VAIBHAVKUMAR (ADT26COMM0727)
"""

from data.sample_data import initial_orders
from structure.stack import OrderStack


def run_tests():
    print("=" * 65)
    print("            TESTING ORDER ACTION STACK (LIFO)")
    print("=" * 65)

    # 1. Initialize empty stack
    action_stack = OrderStack()
    assert action_stack.is_empty() is True, "New stack must be empty"
    assert action_stack.size() == 0, "Initial size must be 0"

    # 2. Test empty stack safety
    print("\n1. Testing safety on empty stack pop & peek:")
    empty_pop = action_stack.pop()
    assert empty_pop is None, "Popping empty stack must return None without crashing"
    empty_peek = action_stack.peek()
    assert empty_peek is None, "Peeking empty stack must return None"

    # 3. Push order actions
    print("\n2. Pushing 3 order actions onto the stack:")
    action1 = {"action_type": "PLACE_ORDER", "order_id": 501, "description": "Placed order for Madhav Patel"}
    action2 = {"action_type": "PLACE_ORDER", "order_id": 502, "description": "Placed order for Aarav Sharma"}
    action3 = {"action_type": "PROCESS_ORDER", "order_id": 501, "description": "Kitchen prepared order #501"}

    action_stack.push(action1)
    action_stack.push(action2)
    action_stack.push(action3)

    assert action_stack.size() == 3, "Stack size should be 3"
    assert action_stack.is_empty() is False, "Stack should not be empty"

    # 4. Display stack
    print("\n3. Displaying Stack contents (Top to Bottom):")
    action_stack.display()

    # 5. Peek top action
    print("\n4. Peeking at Top Action without removing:")
    top_item = action_stack.peek()
    print("Top item:", top_item)
    assert top_item["order_id"] == 501 and top_item["action_type"] == "PROCESS_ORDER", "Top should be action3"
    assert action_stack.size() == 3, "Peek must not modify stack size"

    # 6. Pop top action (LIFO)
    print("\n5. Popping Top Action (Undo latest action):")
    popped1 = action_stack.pop()
    print("Popped item:", popped1)
    assert popped1["action_type"] == "PROCESS_ORDER", "LIFO pop must return the most recent action"
    assert action_stack.size() == 2, "Stack size should decrease to 2"

    # 7. Pop second action
    popped2 = action_stack.pop()
    assert popped2["order_id"] == 502, "Next pop should return action2"

    # 8. Pop last action
    popped3 = action_stack.pop()
    assert popped3["order_id"] == 501, "Final pop should return action1"
    assert action_stack.is_empty() is True, "Stack should now be empty"

    print("\n" + "=" * 65)
    print("       ALL ORDER STACK TESTS PASSED SUCCESSFULLY! (6/6)")
    print("=" * 65)


if __name__ == "__main__":
    run_tests()
