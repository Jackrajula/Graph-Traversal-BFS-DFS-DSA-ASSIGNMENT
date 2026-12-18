# Graph Traversal Algorithms: Breadth-First Search (BFS) & Depth-First Search (DFS)

JACK RAJULA OTIENO
CIT-227-081/2025
DSA ASSIGNMENT
17 December, 2026



## 1. Overview & Sample Graph Topology
Graph traversal is the systematic process of visiting every vertex (node) in a graph exactly once. To demonstrate and verify both algorithms consistently, we use the following undirected, unweighted graph consisting of **6 vertices** (`A, B, C, D, E, F`) starting from root vertex **`A`**:

```text
        A
       / \
      B   C
     / \   \
    D   E---F
```

### Adjacency List Representation
* **`A`**: `['B', 'C']`
* **`B`**: `['A', 'D', 'E']`
* **`C`**: `['A', 'F']`
* **`D`**: `['B']`
* **`E`**: `['B', 'F']`
* **`F`**: `['C', 'E']`

---

## 2. Part (i): Formal Algorithms

### A. Breadth-First Search (BFS) Algorithm
BFS explores the graph **level by level**, visiting all immediate neighbors of a vertex before moving deeper. It relies on a **Queue (FIFO — First-In, First-Out)** data structure.

```text
ALGORITHM BFS(Graph, start_node)
INPUT:  A connected graph G = (V, E) and a starting vertex start_node
OUTPUT: Order of visited vertices

1.  INITIALIZE an empty Set called 'visited'
2.  INITIALIZE an empty Queue called 'queue'
3.  ADD start_node to 'visited'
4.  ENQUEUE start_node into 'queue'
5.  WHILE 'queue' is NOT empty DO:
6.      current_node ← DEQUEUE front element from 'queue'
7.      PRINT current_node
8.      FOR EACH neighbor IN Graph[current_node] DO:
9.          IF neighbor is NOT in 'visited' THEN:
10.             ADD neighbor to 'visited'
11.             ENQUEUE neighbor into 'queue'
12.         END IF
13.     END FOR
14. END WHILE
END ALGORITHM
```

* **Expected BFS Traversal Trace (Start = `A`):** `A → B → C → D → E → F`

---

### B. Depth-First Search (DFS) Algorithm
DFS explores **branch by branch**, plunging as deep as possible down a single path before backtracking to unexplored branches. It relies on a **Stack (LIFO — Last-In, First-Out)** data structure (or the system call stack via recursion).

```text
ALGORITHM DFS_Iterative(Graph, start_node)
INPUT:  A connected graph G = (V, E) and a starting vertex start_node
OUTPUT: Order of visited vertices

1.  INITIALIZE an empty Set called 'visited'
2.  INITIALIZE an empty Stack called 'stack'
3.  PUSH start_node onto 'stack'
4.  WHILE 'stack' is NOT empty DO:
5.      current_node ← POP top element from 'stack'
6.      IF current_node is NOT in 'visited' THEN:
7.          ADD current_node to 'visited'
8.          PRINT current_node
9.          FOR EACH neighbor IN REVERSE(Graph[current_node]) DO:
10.             IF neighbor is NOT in 'visited' THEN:
11.                 PUSH neighbor onto 'stack'
12.             END IF
13.         END FOR
14.     END IF
15. END WHILE
END ALGORITHM
```

* **Expected DFS Traversal Trace (Start = `A`):** `A → B → D → E → F → C`

---

## 3. Complexity & Comparative Analysis

| Metric / Feature | Breadth-First Search (BFS) | Depth-First Search (DFS) |
| :--- | :--- | :--- |
| **Core Data Structure** | Queue (FIFO) | Stack (LIFO) / Call Stack |
| **Time Complexity** | $O(V + E)$ | $O(V + E)$ |
| **Space Complexity** | $O(V)$ *(stores widest level)* | $O(V)$ *(stores deepest path)* |
| **Shortest Path Guarantee** | **Yes** (for unweighted graphs) | **No** |
| **Primary Use Cases** | Shortest path routing, web crawlers, peer-to-peer networks | Cycle detection, topological sorting, maze/puzzle solving |

*(Where $V$ = number of vertices and $E$ = number of edges)*

---

## 4. Part (ii): Program Implementations
* **[`bfs.py`](./bfs.py)** — Clean Python implementation of Breadth-First Search using `collections.deque` for $O(1)$ queue operations.
* **[`dfs.py`](./dfs.py)** — Clean Python implementation of Depth-First Search featuring both iterative (stack-based) and recursive approaches.

