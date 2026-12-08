"""
OrderPriorityQueue Implementation.
Serves VIP, Express, and urgent catering orders before standard orders.
Lower numerical priority value = higher precedence (1 = VIP, 2 = Express, 3 = Normal).
"""


class OrderPriorityQueue:
    def __init__(self):
        """Initialize an empty priority order queue."""
        self.queue = []

    def enqueue(self, order, priority=3):
        """
        Add an order with an assigned priority rank.
        :param order: Order dictionary or customer record.
        :param priority: Integer priority (1=VIP/Urgent, 2=Express, 3=Normal).
        """
        self.queue.append({
            "order": order,
            "priority": priority
        })

    def dequeue(self):
        """
        Remove and return the order with the highest priority (minimum priority number).
        If priorities are equal, the earlier arrived order is served (FIFO tie-breaking).
        :return: Highest priority order, or None if empty.
        """
        if not self.queue:
            print("Priority Queue is empty.")
            return None

        highest_priority_item = min(
            self.queue, key=lambda item: item["priority"]
        )
        self.queue.remove(highest_priority_item)
        return highest_priority_item["order"]

    def peek(self):
        """
        View the highest priority order without removing it.
        :return: Highest priority order, or None if empty.
        """
        if not self.queue:
            print("Priority Queue is empty.")
            return None

        highest_priority_item = min(
            self.queue, key=lambda item: item["priority"]
        )
        return highest_priority_item["order"]

    def is_empty(self):
        """Check if the priority queue is empty."""
        return len(self.queue) == 0

    def size(self):
        """Return the number of orders in the priority queue."""
        return len(self.queue)

    def display(self):
        """Display all orders sorted by priority rank."""
        if not self.queue:
            print("Priority Queue is empty.")
            return

        print("\nOrders in Priority Queue (Ranked by Precedence):")
        sorted_queue = sorted(self.queue, key=lambda item: item["priority"])

        priority_labels = {1: "VIP / Urgent", 2: "Express", 3: "Normal"}

        for idx, item in enumerate(sorted_queue, 1):
            order = item["order"]
            pri = item["priority"]
            label = priority_labels.get(pri, f"Priority {pri}")

            if isinstance(order, dict):
                oid = order.get("order_id", order.get("id", "N/A"))
                cust = order.get("customer_name", order.get("name", "Guest"))
                amt = order.get("total_amount", 0.0)
                print(f" {idx}. [Rank {pri} - {label}] Order #{oid} | Customer: {cust} | Amount: Rs. {amt:.2f}")
            else:
                print(f" {idx}. [Rank {pri} - {label}] {order}")
