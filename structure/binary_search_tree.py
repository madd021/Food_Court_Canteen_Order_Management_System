"""
BinarySearchTree Implementation.
Used for indexing and fast logarithmic search of canteen orders by order ID.
"""


class BSTNode:
    def __init__(self, order_id, order_data=None):
        """
        Initialize a node in the Binary Search Tree.
        :param order_id: Integer unique order ID (key).
        :param order_data: Optional dictionary containing full order record.
        """
        self.order_id = order_id
        self.order_data = order_data
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        """Initialize an empty Binary Search Tree."""
        self.root = None

    def insert(self, order_id, order_data=None):
        """
        Insert an order ID and optional data into the BST.
        :param order_id: Integer key.
        :param order_data: Associated order dictionary.
        """
        if self.root is None:
            self.root = BSTNode(order_id, order_data)
        else:
            self._insert_recursive(self.root, order_id, order_data)

    def _insert_recursive(self, current, order_id, order_data):
        if order_id < current.order_id:
            if current.left is None:
                current.left = BSTNode(order_id, order_data)
            else:
                self._insert_recursive(current.left, order_id, order_data)
        elif order_id > current.order_id:
            if current.right is None:
                current.right = BSTNode(order_id, order_data)
            else:
                self._insert_recursive(current.right, order_id, order_data)
        else:
            # Key already exists: update data if provided
            if order_data is not None:
                current.order_data = order_data
            print(f"Order ID {order_id} already indexed in BST.")

    def search(self, order_id):
        """
        Search for an order ID in the BST.
        :param order_id: Integer order ID to search.
        :return: True if found (or order_data if available), False if not found.
        """
        node = self._search_recursive(self.root, order_id)
        if node is not None:
            return node.order_data if node.order_data is not None else True
        return False

    def _search_recursive(self, current, order_id):
        if current is None or current.order_id == order_id:
            return current
        if order_id < current.order_id:
            return self._search_recursive(current.left, order_id)
        return self._search_recursive(current.right, order_id)

    def search_with_path(self, order_id):
        """
        Search for an order ID and return search path and comparison count.
        Useful for academic explanation and GUI visualization.
        :param order_id: Integer order ID.
        :return: Tuple (found_node, comparisons_count, path_list)
        """
        comparisons = 0
        path = []
        current = self.root

        while current is not None:
            comparisons += 1
            path.append(current.order_id)
            if current.order_id == order_id:
                return (current, comparisons, path)
            elif order_id < current.order_id:
                current = current.left
            else:
                current = current.right

        return (None, comparisons, path)

    def inorder(self):
        """Perform inorder traversal (Left, Root, Right) to print IDs in ascending order."""
        print("Order IDs in ascending order (Inorder Traversal):")
        self._inorder_recursive(self.root)
        print()

    def _inorder_recursive(self, current):
        if current is not None:
            self._inorder_recursive(current.left)
            print(current.order_id, end=" ")
            self._inorder_recursive(current.right)

    def get_inorder_list(self):
        """Return a list of all order IDs in ascending order."""
        result = []
        self._get_inorder_list_recursive(self.root, result)
        return result

    def _get_inorder_list_recursive(self, current, result):
        if current is not None:
            self._get_inorder_list_recursive(current.left, result)
            result.append(current.order_id)
            self._get_inorder_list_recursive(current.right, result)
