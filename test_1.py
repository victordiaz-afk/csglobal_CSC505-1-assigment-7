class GraphList:
    def __init__(self, edges, vertices=None, directed=False):
        # If number of vertices not given, infer it from edges
        if vertices is None:
            max_vertex = -1
            for u, v in edges:
                if u > max_vertex:
                    max_vertex = u
                if v > max_vertex:
                    max_vertex = v
            vertices = max_vertex + 1

        self.vertices_num = vertices
        self.directed = directed

        # Create empty adjacency list
        self.adj = [[] for _ in range(self.vertices_num)]

        # Add edges
        for u, v in edges:
            self.adj[u].append(v)
            if not self.directed:
                self.adj[v].append(u)

    def print_list(self):
        print("Adjacency List:")
        for i in range(self.vertices_num):
            print(f"{i}: {self.adj[i]}")