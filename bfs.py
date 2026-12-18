"""
Breadth-First Search (BFS) Implementation
-----------------------------------------
Time Complexity:  O(V + E)
Space Complexity: O(V)
"""

from collections import deque


def bfs(graph: dict[str, list[str]], start_node: str) -> list[str]:
    """
    Performs Breadth-First Search on an adjacency list graph.

    Args:
        graph: Dictionary mapping each vertex to a list of neighboring vertices.
        start_node: The vertex from which traversal begins.

    Returns:
        A list of vertices in the exact order they were visited.
    """
    if start_node not in graph:
        raise ValueError(f"Start node '{start_node}' does not exist in the graph.")

    visited: set[str] = set()
    queue: deque[str] = deque([start_node])
    traversal_order: list[str] = []

    visited.add(start_node)

    while queue:
        # Dequeue from the front in O(1) time
        current_node = queue.popleft()
        traversal_order.append(current_node)

        # Explore all unvisited adjacent vertices
        for neighbor in graph[current_node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return traversal_order


if __name__ == "__main__":
    # Sample undirected graph matching README topology
    sample_graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }

    start = "A"
    result = bfs(sample_graph, start)

    print("=== Breadth-First Search (BFS) ===")
    print(f"Start Vertex:    {start}")
    print(f"Traversal Order: {' -> '.join(result)}")
