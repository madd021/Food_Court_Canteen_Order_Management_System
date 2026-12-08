"""
CanteenGraph Implementation (Adjacency List Graph).
Represents interconnected food counters, preparation stations, billing desk, and pickup areas.
Supports Breadth-First Search (BFS) and Depth-First Search (DFS) traversals.
"""

from collections import deque


class CanteenGraph:
    def __init__(self):
        """Initialize an empty canteen counter network graph."""
        self.graph = {}

    def add_counter(self, counter_name):
        """
        Add a food counter or preparation station to the network.
        :param counter_name: String name of the counter/station.
        """
        if counter_name not in self.graph:
            self.graph[counter_name] = []
            print(f"Counter '{counter_name}' added to food court network.")
        else:
            print(f"Counter '{counter_name}' already exists.")

    def add_connection(self, counter1, counter2):
        """
        Create a bidirectional connection/route between two food counters.
        :param counter1: Name of the first station.
        :param counter2: Name of the second station.
        """
        if counter1 not in self.graph:
            self.add_counter(counter1)
        if counter2 not in self.graph:
            self.add_counter(counter2)

        if counter2 not in self.graph[counter1]:
            self.graph[counter1].append(counter2)
        if counter1 not in self.graph[counter2]:
            self.graph[counter2].append(counter1)

        print(f"Connection added: {counter1} <---> {counter2}")

    def display_graph(self):
        """Display the adjacency list representing all counter connections."""
        print("\nFood Court Counter & Station Network (Adjacency List):")
        for counter, connections in self.graph.items():
            connected_str = ", ".join(connections) if connections else "No connections"
            print(f"  [{counter}] --> {connected_str}")

    def bfs(self, start_counter):
        """
        Perform Breadth-First Search (BFS) traversal starting from a counter.
        Explores all immediate neighboring counters layer by layer using a FIFO queue.
        :param start_counter: Name of starting station.
        """
        order = self.get_bfs_order(start_counter)
        if order is None:
            print(f"Counter '{start_counter}' not found in network.")
            return

        print(f"\nBFS Traversal from '{start_counter}':")
        print(" -> ".join(order))

    def get_bfs_order(self, start_counter):
        """
        Return ordered list of counters visited during BFS traversal.
        :param start_counter: Name of starting station.
        :return: List of visited counter names in BFS order.
        """
        if start_counter not in self.graph:
            return None

        visited = set()
        queue = deque([start_counter])
        traversal_order = []

        while queue:
            counter = queue.popleft()
            if counter not in visited:
                traversal_order.append(counter)
                visited.add(counter)

                for neighbor in self.graph[counter]:
                    if neighbor not in visited:
                        queue.append(neighbor)

        return traversal_order

    def dfs(self, start_counter):
        """
        Perform Depth-First Search (DFS) traversal starting from a counter.
        Explores deep along each transit route before backtracking.
        :param start_counter: Name of starting station.
        """
        order = self.get_dfs_order(start_counter)
        if order is None:
            print(f"Counter '{start_counter}' not found in network.")
            return

        print(f"\nDFS Traversal from '{start_counter}':")
        print(" -> ".join(order))

    def get_dfs_order(self, start_counter):
        """
        Return ordered list of counters visited during DFS traversal.
        :param start_counter: Name of starting station.
        :return: List of visited counter names in DFS order.
        """
        if start_counter not in self.graph:
            return None

        visited = set()
        traversal_order = []
        self._dfs_recursive(start_counter, visited, traversal_order)
        return traversal_order

    def _dfs_recursive(self, counter, visited, traversal_order):
        visited.add(counter)
        traversal_order.append(counter)

        for neighbor in self.graph.get(counter, []):
            if neighbor not in visited:
                self._dfs_recursive(neighbor, visited, traversal_order)

    def get_adjacent_counters(self, counter):
        """Return list of counters directly connected to the specified counter."""
        return self.graph.get(counter, [])
