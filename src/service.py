import os
import random

from src.domain import Graph


class Service:
    def __init__(self, repository):
        self.repo = repository

    def get_nr_vertices(self):
        return self.repo.graph.get_nr_of_vertices()

    # except: raise ValueError("Couldn't read file")

    def read_graph(self):
        self.repo.read_file()

    def print_all(self):
        return self.repo.printall()

    def check_edge(self, i, j):
        if i not in self.repo.graph.list_vertices or j not in self.repo.graph.list_vertices:
            return False
        return self.repo.graph.is_edge(i, j)

    def get_degree(self, vertex):
        if vertex not in self.repo.graph.list_vertices:
            return -1, -1
        return self.repo.graph.get_in_degree(vertex), self.repo.graph.get_out_degree(vertex)

    def out_edges(self, vertex):
        if vertex not in self.repo.graph.list_vertices:
            return [-1]
        return self.repo.graph.get_out_edges(vertex)

    def in_edges(self, vertex):
        if vertex not in self.repo.graph.list_vertices:
            return [-1]
        return self.repo.graph.get_in_edges(vertex)

    def get_cost(self, i, j):
        return self.repo.graph.get_edge(i, j)

    def add_vertex(self, v):
        self.repo.add_vertex(v)

    def remove_vertex(self, v):
        self.repo.remove_vertex(v)

    def add_edge(self, i, j, cost):
        if i not in self.repo.graph.list_vertices or j not in self.repo.graph.list_vertices:
            raise ValueError("Invalid vertices")
        if self.check_edge(i, j):
            raise ValueError("Edge already exists")
        else:
            self.repo.add_edge(i, j, cost)
            return "Edge added"

    def remove_edge(self, i, j):
        if i not in self.repo.graph.list_vertices or j not in self.repo.graph.list_vertices:
            return "Invalid vertices"
        if not self.check_edge(i, j):
            return "Edge does not exist"
        else:
            self.repo.remove_edge(i, j)
            return "Edge removed"

    def modify_edge(self, i, j, cost):
        if i not in self.repo.graph.list_vertices or j not in self.repo.graph.list_vertices:
            return "Invalid vertices"
        if not self.check_edge(i, j):
            return "Edge does not exist"
        else:
            self.repo.modify_edge(i, j, cost)
            return "Edge modified"

    def copy_graph(self):
        return self.repo.copy_graph()

    def random_graph(self, vertices, edges, filename):
        if (edges > vertices * (vertices)):
            raise ValueError("Invalid number of edges")
        # file validation
        x = len(filename) - 1
        if (x < 4 or filename[x - 3] != '.' or filename[x - 2] != 't' or filename[x - 1] != 'x' or filename[x] != 't'):
            raise ValueError("Invalid filename format")
        if os.path.isfile(filename):
            raise ValueError("File already exists")
        self.repo.vertices = vertices
        self.repo.edges = edges
        self.repo.filename = filename
        self.repo.graph = Graph(vertices, 0)

        # Initialize vertices
        for v in range(vertices):
            self.repo.graph.add(v)

        e = 0

        max_attempts = edges * 2  # Limit attempts to avoid infinite loop
        attempts = 0

        while e < edges and attempts < max_attempts:
            try:
                i = random.randint(0, vertices - 1)
                j = random.randint(0, vertices - 1)
                cost = random.randint(0, 50)

                if i != j:  # Avoid self-loops
                    self.add_edge(i, j, cost)
                    e += 1
            except ValueError:
                pass
            attempts += 1

        if e < edges:
            raise ValueError("Could not generate requested number of edges")

        self.repo.write_file()

    def get_components(self):
        return self.repo.get_components()

    def dijkstra_s(self, v1, v2):
        if(v1 not in self.repo.graph.list_vertices or v2 not in self.repo.graph.list_vertices):
            raise ValueError("Invalid vertices")
        return self.repo.dijkstra(v1, v2)

    def get_topological_sort(self):
        return self.repo.topological_sort()

    def get_max_cost(self, v1, v2):
        return self.repo.max_cost_path(v1, v2)

    def color(self):
        return self.repo.color()