"""
OrderLinkedList Implementation (Singly Linked List).
Used to maintain dynamic chain of active orders in the food court.
"""


class OrderNode:
    def __init__(self, order):
        """
        Initialize a linked list node for an order.
        :param order: Dictionary containing order information.
        """
        self.order = order
        self.next = None


class OrderLinkedList:
    def __init__(self):
        """Initialize an empty singly linked list for active orders."""
        self.head = None

    def add_order(self, order):
        """
        Append a new order node to the end of the linked list.
        :param order: Order dictionary to add.
        """
        new_node = OrderNode(order)
        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def display_orders(self):
        """Traverse the linked list and display all active orders."""
        if self.head is None:
            print("No active orders in the linked list.")
            return

        print("Active Orders in Linked List:")
        current = self.head
        idx = 1
        while current is not None:
            ord_data = current.order
            oid = ord_data.get("order_id", ord_data.get("id", "N/A"))
            cust = ord_data.get("customer_name", ord_data.get("name", "Guest"))
            amt = ord_data.get("total_amount", 0.0)
            status = ord_data.get("status", "Pending")
            print(f" {idx}. Order #{oid} | Customer: {cust} | Amount: Rs. {amt:.2f} | Status: {status}")
            current = current.next
            idx += 1

    def search_order(self, order_id):
        """
        Search for an order in the linked list by order ID.
        :param order_id: Integer order ID to search.
        :return: Order dictionary if found, else None.
        """
        current = self.head
        while current is not None:
            curr_id = current.order.get("order_id", current.order.get("id"))
            if curr_id == order_id:
                return current.order
            current = current.next
        return None

    def delete_order(self, order_id):
        """
        Delete an order node from the linked list by updating next pointers.
        :param order_id: Integer order ID of order to remove.
        :return: True if deleted successfully, False otherwise.
        """
        if self.head is None:
            print("Linked list is empty. No orders to delete.")
            return False

        # If head node matches
        head_id = self.head.order.get("order_id", self.head.order.get("id"))
        if head_id == order_id:
            self.head = self.head.next
            print(f"Order #{order_id} deleted successfully from linked list.")
            return True

        current = self.head
        while current.next is not None:
            next_id = current.next.order.get("order_id", current.next.order.get("id"))
            if next_id == order_id:
                current.next = current.next.next
                print(f"Order #{order_id} deleted successfully from linked list.")
                return True
            current = current.next

        print(f"Order #{order_id} not found in linked list.")
        return False

    def update_status(self, order_id, new_status):
        """
        Update the preparation/fulfillment status of an order.
        :param order_id: Integer order ID.
        :param new_status: String new status (e.g., 'Preparing', 'Ready', 'Completed').
        :return: True if updated, False otherwise.
        """
        order = self.search_order(order_id)
        if order:
            order["status"] = new_status
            return True
        return False

    def get_all_orders(self):
        """Return a Python list of all order dictionaries stored in the linked list."""
        orders = []
        current = self.head
        while current is not None:
            orders.append(current.order)
            current = current.next
        return orders

    def is_empty(self):
        """Check if the linked list has no order nodes."""
        return self.head is None

    def count(self):
        """Return the total number of nodes in the linked list."""
        cnt = 0
        current = self.head
        while current is not None:
            cnt += 1
            current = current.next
        return cnt
