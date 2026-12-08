"""
OrderStack Implementation (LIFO - Last-In, First-Out).
Used for tracking and undoing the latest supported order actions in the canteen.
"""


class OrderStack:
    def __init__(self):
        """Initialize an empty order action stack."""
        self.stack = []

    def push(self, action):
        """
        Push an action or order onto the top of the stack.
        :param action: Dictionary or object representing the order action.
        """
        self.stack.append(action)

    def pop(self):
        """
        Remove and return the most recently pushed action (LIFO).
        :return: The top action record, or None if the stack is empty.
        """
        if not self.stack:
            print("Action Stack is empty. Nothing to undo.")
            return None
        return self.stack.pop()

    def peek(self):
        """
        View the most recent action without removing it.
        :return: The top action record, or None if the stack is empty.
        """
        if not self.stack:
            print("Action Stack is empty.")
            return None
        return self.stack[-1]

    def is_empty(self):
        """Check if the stack is empty."""
        return len(self.stack) == 0

    def size(self):
        """Return the number of actions in the stack."""
        return len(self.stack)

    def display(self):
        """Display all actions currently recorded in the stack (top to bottom)."""
        if not self.stack:
            print("Action Stack is empty.")
            return

        print("Recent Actions in Stack (Top to Bottom):")
        for idx, item in enumerate(reversed(self.stack), 1):
            if isinstance(item, dict):
                action_type = item.get("action_type", "ORDER_ACTION")
                order_id = item.get("order_id", item.get("id", "N/A"))
                desc = item.get("description", str(item))
                print(f" {idx}. [{action_type}] Order #{order_id} - {desc}")
            else:
                print(f" {idx}. {item}")
