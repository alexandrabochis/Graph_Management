class Graph:
    def __init__(self, vertices, edges):
        self.din = {}
        self.dout = {}
        self.vertices = vertices
        self.edges = edges
        self.dcosts = {}
        self.list_vertices = []

    def get_edge(self, i, j):
        return self.dcosts.get((i, j))

    def set_edge(self, i, j, d):
        if i not in self.list_vertices or j not in self.list_vertices:
            raise ValueError("One or both vertices do not exist")
        if j not in self.dout[i]:
            raise ValueError("Edge does not exist")
        self.dcosts[(i, j)] = d

    def get_nr_of_vertices(self):
        return self.vertices

    def get_vertices(self):
        return self.list_vertices

    def is_edge(self, i, j):
        return j in self.dout.get(i, [])

    def get_in_degree(self, vertex):
        return len(self.din.get(vertex, []))

    def get_out_degree(self, vertex):
        return len(self.dout.get(vertex, []))

    def get_out_edges(self, vertex):
        return self.dout.get(vertex, [])

    def get_in_edges(self, vertex):
        return self.din.get(vertex, [])

    def add(self, v):
        if (v in self.list_vertices): raise ValueError("vertex already exists")
        self.din[v] = []
        self.dout[v] = []
        self.vertices += 1
        self.list_vertices.append(v)

    def parseVertices(self):
        return self.list_vertices

    def remove_vertex(self, v):
        if (v not in self.list_vertices): raise ValueError("vertex does not exist")
        self.vertices -= 1
        self.edges -= len(self.din[v])
        self.edges -= len(self.dout[v])

        for vertex in self.din[v]:
            self.dout[vertex].remove(v)
        for vertex in self.dout[v]:
            self.din[vertex].remove(v)

        self.din.pop(v)
        self.dout.pop(v)
        self.list_vertices.remove(v)

    def add_edge(self, i, j, cost):
        if i not in self.list_vertices or j not in self.list_vertices:
            raise ValueError("One or both vertices do not exist")
        if j in self.dout[i]:
            raise ValueError("Edge already exists")

        self.din[j].append(i)
        self.dout[i].append(j)
        self.dcosts[(i, j)] = cost
        self.edges += 1

    def remove_edge(self, i, j):
        if i not in self.list_vertices or j not in self.list_vertices:
            raise ValueError("One or both vertices do not exist")
        if j not in self.dout[i]:
            raise ValueError("Edge does not exist")

        self.edges -= 1
        self.dout[i].remove(j)
        self.din[j].remove(i)
        self.dcosts.pop((i, j), None)







