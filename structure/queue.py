"""
OrderQueue Implementation (FIFO - First-In, First-Out).
Used for regular order processing in the food court kitchen.
"""


class OrderQueue:
    def __init__(self):
        """Initialize an empty order queue."""
        self.queue = []

    def enqueue(self, order):
        """
        Add a customer order to the rear of the kitchen queue.
        :param order: Dictionary containing order information.
        """
        self.queue.append(order)

    def dequeue(self):
        """
        Remove and return the order at the front of the queue (FIFO).
        :return: Order dictionary, or None if the queue is empty.
        """
        if not self.queue:
            print("Kitchen Order Queue is empty.")
            return None
        return self.queue.pop(0)

    def peek(self):
        """
        View the next order to be prepared without removing it.
        :return: Order dictionary at the front, or None if empty.
        """
        if not self.queue:
            print("Kitchen Order Queue is empty.")
            return None
        return self.queue[0]

    def is_empty(self):
        """Check whether the queue is empty."""
        return len(self.queue) == 0

    def size(self):
        """Return the total number of orders waiting in the queue."""
        return len(self.queue)

    def display(self):
        """Display all waiting orders in queue from front to rear."""
        if not self.queue:
            print("No orders waiting in the kitchen queue.")
            return

        print("Orders Waiting in Kitchen Queue (Front to Rear):")
        for idx, order in enumerate(self.queue, 1):
            order_id = order.get("order_id", order.get("id", "N/A"))
            customer = order.get("customer_name", order.get("name", "Guest"))
            total = order.get("total_amount", order.get("price", 0.0))
            status = order.get("status", "Pending")
            print(f" {idx}. Order #{order_id} | Customer: {customer} | Amount: Rs. {total:.2f} | Status: {status}")
