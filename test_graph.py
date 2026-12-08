"""
Unit and functional test for CanteenGraph (Adjacency List Graph).
Tests food counter network construction, route connections, BFS and DFS traversals.
Student: PATEL MADHAV VAIBHAVKUMAR (ADT26COMM0727)
"""

from structure.graph import CanteenGraph


def run_tests():
    print("=" * 65)
    print("            TESTING CANTEEN COUNTER GRAPH (BFS & DFS)")
    print("=" * 65)

    # 1. Initialize empty graph
    canteen = CanteenGraph()
    assert len(canteen.graph) == 0, "Graph should initially be empty"

    # 2. Add food counters
    print("\n1. Adding food counters and preparation stations:")
    canteen.add_counter("Billing Desk")
    canteen.add_counter("Beverage Counter")
    canteen.add_counter("Burger Station")
    canteen.add_counter("Pizza Station")
    canteen.add_counter("Pickup & Delivery Counter")

    assert "Billing Desk" in canteen.graph, "Billing Desk must be in graph"
    assert len(canteen.graph) == 5, "Graph should contain 5 counters"

    # 3. Connect counters
    print("\n2. Connecting stations to establish order transit pathways:")
    canteen.add_connection("Billing Desk", "Beverage Counter")
    canteen.add_connection("Billing Desk", "Burger Station")
    canteen.add_connection("Burger Station", "Pizza Station")
    canteen.add_connection("Beverage Counter", "Pickup & Delivery Counter")
    canteen.add_connection("Pizza Station", "Pickup & Delivery Counter")

    # 4. Display Adjacency List
    print("\n3. Displaying Graph Adjacency List:")
    canteen.display_graph()

    # 5. Breadth-First Search (BFS)
    print("\n4. Testing Breadth-First Search (BFS) from 'Billing Desk':")
    canteen.bfs("Billing Desk")
    bfs_order = canteen.get_bfs_order("Billing Desk")
    print("BFS Order List:", bfs_order)
    assert bfs_order[0] == "Billing Desk", "BFS must start at Billing Desk"
    assert "Beverage Counter" in bfs_order[:3] and "Burger Station" in bfs_order[:3], "Direct neighbors must be visited in early layer"
    assert len(bfs_order) == 5, "All 5 connected stations should be visited"

    # 6. Depth-First Search (DFS)
    print("\n5. Testing Depth-First Search (DFS) from 'Billing Desk':")
    canteen.dfs("Billing Desk")
    dfs_order = canteen.get_dfs_order("Billing Desk")
    print("DFS Order List:", dfs_order)
    assert dfs_order[0] == "Billing Desk", "DFS must start at Billing Desk"
    assert len(dfs_order) == 5, "All 5 connected stations should be visited"

    # 7. Testing traversal on non-existent station
    print("\n6. Testing traversal on non-existent station:")
    assert canteen.get_bfs_order("Non-Existent Station") is None, "Missing station should return None"

    print("\n" + "=" * 65)
    print("     ALL CANTEEN GRAPH TESTS PASSED SUCCESSFULLY! (6/6)")
    print("=" * 65)


if __name__ == "__main__":
    run_tests()
