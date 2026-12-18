"""
Depth-First Search (DFS) Implementation
---------------------------------------
Includes both Iterative (Stack-based) and Recursive implementations.
Time Complexity:  O(V + E)
Space Complexity: O(V)
"""


def dfs_iterative(graph: dict[str, list[str]], start_node: str) -> list[str]:
    """
    Performs iterative Depth-First Search using an explicit LIFO stack.

    Args:
        graph: Dictionary mapping each vertex to a list of neighboring vertices.
        start_node: The vertex from which traversal begins.

    Returns:
        A list of vertices in the exact order they were visited.
    """
    if start_node not in graph:
        raise ValueError(f"Start node '{start_node}' does not exist in the graph.")

    visited: set[str] = set()
    stack: list[str] = [start_node]
    traversal_order: list[str] = []

    while stack:
        # Pop from the top of the stack in O(1) time
        current_node = stack.pop()

        if current_node not in visited:
            visited.add(current_node)
            traversal_order.append(current_node)

            # Push neighbors in reverse order so leftmost neighbors are popped first
            for neighbor in reversed(graph[current_node]):
                if neighbor not in visited:
                    stack.append(neighbor)

    return traversal_order


def dfs_recursive(
    graph: dict[str, list[str]],
    current_node: str,
    visited: set[str] | None = None,
    traversal_order: list[str] | None = None,
) -> list[str]:
    """
    Performs recursive Depth-First Search using the call stack.
    """
    if current_node not in graph:
        raise ValueError(f"Node '{current_node}' does not exist in the graph.")

    if visited is None:
        visited = set()
    if traversal_order is None:
        traversal_order = []

    visited.add(current_node)
    traversal_order.append(current_node)

    for neighbor in graph[current_node]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited, traversal_order)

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
    iterative_result = dfs_iterative(sample_graph, start)
    recursive_result = dfs_recursive(sample_graph, start)

    print("=== Depth-First Search (DFS) ===")
    print(f"Start Vertex:      {start}")
    print(f"Iterative Order:   {' -> '.join(iterative_result)}")
    print(f"Recursive Order:   {' -> '.join(recursive_result)}")
