class Graph:
    """
    Graph implementation using adjacency list
    Represents user-product interactions
    """

    def __init__(self):
        self.graph = {}

    def add_vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, u, v):
        """Add interaction between user and product"""
        self.add_vertex(u)
        self.add_vertex(v)
        self.graph[u].append(v)

    def get_neighbors(self, vertex):
        return self.graph.get(vertex, [])

    def display(self):
        for node, neighbors in self.graph.items():
            print(f"{node} -> {neighbors}")
