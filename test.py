from graph import MatrixGraph         
from graph_list import GraphList
from datetime import datetime
import random
from tools import depth_first_search_list, depth_first_search_matrix, breadth_first_search_list, breadth_first_search_matrix



def build_random_edges(n_vertices, n_edges, zero_based=True):
    """Create a list of random edges with valid indices."""
    edges = []
    lo = 0 if zero_based else 1
    hi = n_vertices - 1 if zero_based else n_vertices
    for _ in range(n_edges):
        u = random.randint(lo, hi)
        v = random.randint(lo, hi)
        edges.append((u, v))
    return edges

def matrixsetup():
    RANDOM_NUM_VERTICES = random.randint(3, 5)
    RANDOM_NUM_EDGES = random.randint(1, RANDOM_NUM_VERTICES - 1)

    print("Number of vertices:", RANDOM_NUM_VERTICES)
    print("Number of edges:", RANDOM_NUM_EDGES)
    print("----------------------")

    # Use 0-based indices to match Python lists
    Edges = build_random_edges(RANDOM_NUM_VERTICES, RANDOM_NUM_EDGES, zero_based=True)
    for e in Edges:
        print("edge:", e)
    print("All edges:", Edges)
    print("--------------------------")

    g_list = GraphList(edges=Edges, vertices=RANDOM_NUM_VERTICES, directed=False)
    g_mat = MatrixGraph(edges=Edges, vertices=RANDOM_NUM_VERTICES, directed=False)
    return g_list, g_mat

# -----------------------------
# Main test runner
# -----------------------------

def main():
    # Display current date/time
    now = datetime.now()
    print("====================================")
    print("Test run")
    print("====================================\n")

    # Build graphs
    g_list, g_mat = matrixsetup()

    print("\n=== Adjacency List Graph ===")
    g_list.describe() if hasattr(g_list, "describe") else g_list.print_list()

    # Add vertex and edge
    print("\n[GraphList] Adding a vertex and connecting it to 0 (if possible)...")
    new_idx = g_list.add_vertex() if hasattr(g_list, "add_vertex") else None
    if new_idx is not None and g_list.vertices_num > 1 and hasattr(g_list, "add_edge"):
        g_list.add_edge(new_idx, 0)
    g_list.print_list()

    # BFS/DFS on list
    print("\nBFS (list) from 0:", breadth_first_search_list(g_list.adj, 0))
    print("DFS (list) from 0:", depth_first_search_list(g_list.adj, 0))

    # Shortest paths (list)
    if hasattr(g_list, "distances"):
        dist, parent = g_list.distances(0)
        print("Distances from 0 (list):", dist)
    if hasattr(g_list, "shortest_path"):
        # Try a random destination
        dst = min(2, g_list.vertices_num - 1)
        print(f"Shortest path 0 -> {dst} (list):", g_list.shortest_path(0, dst))
    if hasattr(g_list, "all_pairs_shortest_paths"):
        print("All-pairs shortest paths (list):", g_list.all_pairs_shortest_paths())

    print("\n=== Adjacency Matrix Graph ===")
    g_mat.describe() if hasattr(g_mat, "describe") else g_mat.print_matrix()


    # Add vertex and edge (matrix)
    print("\n[MatrixGraph] Adding a vertex and connecting it to 0 (if possible)...")
    new_idx_m = g_mat.add_vertex() if hasattr(g_mat, "add_vertex") else None
    if new_idx_m is not None and g_mat.vertices_num > 1 and hasattr(g_mat, "add_edge"):
        g_mat.add_edge(new_idx_m, 0)
    g_mat.print_matrix()

    # BFS/DFS on matrix
    print("\nBFS (matrix) from 0:", breadth_first_search_matrix(g_mat.matrix, 0))
    print("DFS (matrix) from 0:", depth_first_search_matrix(g_mat.matrix, 0))

    # Shortest paths (matrix)
    if hasattr(g_mat, "distances"):
        dist_m, parent_m = g_mat.distances(0)
        print("Distances from 0 (matrix):", dist_m)
    if hasattr(g_mat, "shortest_path"):
        dst = min(2, g_mat.vertices_num - 1)
        print(f"Shortest path 0 -> {dst} (matrix):", g_mat.shortest_path(0, dst))
    if hasattr(g_mat, "all_pairs_shortest_paths"):
        print("All-pairs shortest paths (matrix):", g_mat.all_pairs_shortest_paths())

    print("\n=== Done ===")

if __name__ == "__main__":
    main()