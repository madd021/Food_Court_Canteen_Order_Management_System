"""
Unit and functional test for BinarySearchTree (BST).
Tests order ID hierarchical indexing, logarithmic searching, and inorder sorted traversal.
Student: PATEL MADHAV VAIBHAVKUMAR (ADT26COMM0727)
"""

from structure.binary_search_tree import BinarySearchTree


def run_tests():
    print("=" * 65)
    print("             TESTING BINARY SEARCH TREE (BST)")
    print("=" * 65)

    # 1. Initialize empty BST
    tree = BinarySearchTree()
    assert tree.root is None, "New tree root should be None"

    # 2. Search on empty tree
    print("\n1. Searching on empty tree:")
    assert tree.search(501) is False, "Searching empty BST must return False"

    # 3. Insert order IDs in balanced insertion order
    print("\n2. Inserting Order IDs: 503, 501, 505, 502, 504")
    tree.insert(503, {"order_id": 503, "customer": "Diya"})
    tree.insert(501, {"order_id": 501, "customer": "Madhav"})
    tree.insert(505, {"order_id": 505, "customer": "Kavya"})
    tree.insert(502, {"order_id": 502, "customer": "Aarav"})
    tree.insert(504, {"order_id": 504, "customer": "Rohan"})

    # 4. Inorder traversal (must be strictly ascending)
    print("\n3. Performing Inorder Traversal:")
    tree.inorder()
    sorted_ids = tree.get_inorder_list()
    print("Inorder List:", sorted_ids)
    assert sorted_ids == [501, 502, 503, 504, 505], "Inorder traversal must produce sorted list"

    # 5. Search for existing order IDs
    print("\n4. Searching for existing Order ID 505:")
    res_505 = tree.search(505)
    print("Result:", res_505)
    assert res_505 is not False and res_505["customer"] == "Kavya", "Order #505 should be found"

    print("\n5. Searching for missing Order ID 999:")
    res_999 = tree.search(999)
    print("Result:", res_999)
    assert res_999 is False, "Order #999 should not be found"

    # 6. Test search with traversal path and step counting
    print("\n6. Searching with Path and Comparison Count for Order ID 502:")
    node, steps, path = tree.search_with_path(502)
    print(f"Found: {node.order_id} | Comparisons: {steps} | Path: {' -> '.join(map(str, path))}")
    assert node is not None and node.order_id == 502, "Node 502 should be located"
    assert path == [503, 501, 502], f"Expected path [503, 501, 502], got {path}"
    assert steps == 3, f"Expected 3 steps, got {steps}"

    print("\n" + "=" * 65)
    print("    ALL BINARY SEARCH TREE TESTS PASSED SUCCESSFULLY! (6/6)")
    print("=" * 65)


if __name__ == "__main__":
    run_tests()
