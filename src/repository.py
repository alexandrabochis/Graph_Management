from asyncore import write

from domain import Graph

class Repository:
    def __init__(self, file):
        self.filename = file
        self.vertices = 0
        self.edges = 0
        self.graph = Graph(self.vertices, self.edges)
        try:
            with open(self.filename, 'r') as f:
                pass
        except FileNotFoundError:
            pass


    def read_file(self):
        din = {}
        dout = {}
        dcosts ={}
        list_vertices = []

        with open(self.filename, 'r') as f:
            first_line = f.readline().strip().split()
            vertices, edges = map(int, first_line)
            self.vertices = int(vertices)
            self.edges = int(edges)
            for i in range(vertices):
                din[i] = []
                dout[i] = []
                list_vertices.append(i)
            for line in f:
                v1, v2, c = line.strip().split()
                v1 = int(v1)
                v2 = int(v2)
                c = int(c)
                if v1 not in dout:
                    dout[v1] = [v2]
                else: dout[v1].append(v2)
                if v2 not in din:
                    din[v2] = [v1]
                else: din[v2].append(v1)
                dcosts[(v1, v2)] = c
        self.graph.dout = dout
        self.graph.din = din
        self.graph.dcosts = dcosts
        self.graph.vertices = vertices
        self.graph.edges = edges
        self.graph.list_vertices = list_vertices

    def write_file(self):
        with open(self.filename, 'w') as f:
            f.write(str(self.graph.vertices) + ' ' + str(self.graph.edges) + '\n')
            for vertex in self.graph.list_vertices:
                if vertex in self.graph.dout:
                    for target in self.graph.dout[vertex]:
                        f.write(str(vertex) + ' ' + str(target) + ' ' + str(self.graph.dcosts[(vertex, target)]) + '\n')


    def printall(self):
        results = []
        self.read_file()
        for vertex in self.graph.list_vertices:
            a = str(vertex) + ': in: ' + str(self.graph.din.get(vertex, [])) + " out: " + str(self.graph.dout.get(vertex, []))
            results.append(a)
        return results



    def add_vertex(self,v):
        self.graph.add(v)
        self.write_file()

    def remove_vertex(self,v):
        self.graph.remove_vertex(v)
        self.write_file()

    def add_edge(self, i, j, cost):
        self.graph.add_edge(i, j, cost)
        self.write_file()

    def remove_edge(self, i, j):
        self.graph.remove_edge(i, j)
        self.write_file()

    def modify_edge(self, i, j, cost):
        self.graph.set_edge(i, j, cost)
        self.write_file()

    def copy_graph(self):
        self.read_file()
        filename = 'Copy_' + self.filename
        with open(filename, 'w') as f:
            f.write(str(self.vertices) + ' ' + str(self.edges) + '\n')
            for vertex in self.graph.list_vertices:
                if vertex in self.graph.dout:
                    for target in self.graph.dout[vertex]:
                        f.write(str(vertex) + ' ' + str(target) + ' ' + str(self.graph.dcosts[(vertex, target)]) + '\n')
        return "Graph has been copied to file " + filename

    def special_read(self):
        dout = {}
        with open(self.filename, 'r') as f:
            first_line = f.readline().strip().split()
            vertices, edges = map(int, first_line)

            for i in range(vertices):
                dout[i] = []
            for line in f:
                v1, v2, c = line.strip().split()
                v1 = int(v1)
                v2 = int(v2)
                if v1 not in dout:
                    dout[v1] = [v2]
                elif v2 not in dout[v1]:
                    dout[v1].append(v2)

                if v2 not in dout:
                    dout[v2] = [v1]
                elif v1 not in dout[v2]:
                    dout[v2].append(v1)

        dout = dout
        vertices = vertices
        edges = edges
        return dout, vertices, edges

    def accessible(self, g, s):
        acc=set()
        acc.add(s)
        list=[s]
        while len(list) > 0:
            x=list[0]
            list = list[1: ]
            for y in g.get_out_edges(x):
                if y not in acc:
                    acc.add(y)
                    list.append(y)
        return acc

    def save_components(self, comp, g):
        new_g = Graph(0,0)
        for v in comp:
            new_g.add(v)
        for v in comp:
            for u in g.get_out_edges(v):
                new_g.add_edge(v, u, -1)

        return new_g


    def write_components(self, graphs):

        file = "comp_" + self.filename
        dout = {}
        with open(file, 'w') as f:
            for g in graphs:
                vertices = list(g.parseVertices())
                edge_set = set()
                nodes = set()

                for v in vertices:
                    for u in g.get_out_edges(v):
                        edge = tuple(sorted((v, u)))
                        edge_set.add(edge)
                        nodes.add(u)
                        nodes.add(v)
                free_nodes = set(vertices) - nodes

                f.write(f"{len(vertices)} {len(edge_set)}\n")

                for v, u in edge_set:
                    f.write(f"{v} {u}\n")

                for node in free_nodes:
                    f.write(f"{node}\n")

                f.write("---\n")


    def get_components(self):
        dout, vertices, edges=self.special_read()
        #### read and save necessary information
        g = Graph(vertices, edges)
        g.dout = dout

        visited = set()
        components = []

        for v in range(vertices):
           if v not in visited:
               component = self.accessible(g, v)
               components.append(component)
               visited.update(component)

        print(components)
        list_of_components = []
        for comp in components:
            list_of_components.append(self.save_components(comp,g))

        self.write_components(list_of_components)


    def dijkstra(self, s, t):
        q = PriorityQueue()
        prev = {}
        dist = {}

        # we start from the last vertex(backwards search)
        q.add(t, 0)
        dist[t]=0
        found = False

        while not q.isEmpty() and not found:
            x = q.pop() # x -> the vertex with the minimum priority

            # y goes through all inbound neighbors of x
            for y in self.graph.din[x]:
                cost = self.graph.dcosts[(y,x)]     # cost from y to x

                #if y was not visited until now or we found a better path
                if y not in dist or dist[x] + cost < dist[y]:
                    dist[y] = dist[x] + cost  # compute the new priority(best distance until now from the last vertex to x)
                    q.add(y, dist[y])   # add it to the priority queue
                    prev[y] = x     # add x to the prev dictionary that will help reconstruct the path

            if x == s:
                found = True

        path = self.reconstruct(prev, s, t) # reconstruct the path
        return dist, path   # return the mimimum distance as well as the path form start to end

    def reconstruct(self, prev, s, t):
        if s not in prev and s != t:  # No path from s to t
            return None

        path = [s]
        current = s

        while  current != t:
            current = prev[current]
            path.append(current)

        return path

    def topological_sort(self):
        result = [] #sorted vertices
        queue = []
        count = {}
        vertices = self.graph.list_vertices

        for v in vertices:
            count[v] = len(self.graph.din[v])       #creating the count array
            if count[v] == 0: queue.append(v)

        while len(queue) > 0:
            x = queue.pop()                 # in the order we found elements with no predecessors
            result.append(x)                # we process them

            for y in self.graph.dout[x]:
                count[y] = count[y] - 1                 # count predecessors if we eliminated a vertex
                if count[y] == 0: queue.append(y)       # if it has no more predecessors we add it to the queue

        if(len(result) < len(vertices)):        # we check if we have a DAG or not
            result = []

        return result

    def max_cost_path(self, a, z):
        prev = {}
        vertices = self.graph.list_vertices
        dist = {}
        for v in vertices:
            dist[v] = 0
            prev[v] = None

        for v in self.topological_sort():
            if(v==z): break
            for y in self.graph.dout[v]:
                cost = self.graph.dcosts[(v,y)]
                if(dist[v] + cost > dist[y]):       # dynamic programming approach
                    dist[y] = dist[v] + cost
                    prev[y] = v


        path = self.build_path(prev, a, z)
        return dist[z], path

    def build_path(self, prev, s, t):
        path = []
        current = t

        while current is not None and current != s:
            path.append(current)
            current = prev[current]

        if current == s:
            path.append(s)
            path.reverse()
            return path
        return []

    def conditions_met(self, v, graph, color, c):
        #check if the color we want to assign does not belong to an adjacent vertex
        for i in range (len(graph[v])):
            if graph[v][i] and color[i] == c:
                return False
        return True

    def color_backtrack(self, graph, color, v):
        if(v == self.graph.vertices):   #end reached
            return True

        for c in range (1,5):
            if self.conditions_met(v, graph, color, c):
                color[v] = c    #found color for node v

                if self.color_backtrack(graph, color,v+1):  #solve for next node
                    return True

                color[v]=0  # if no solution vas found for the next node make the current's color 0
        return False

    def color(self):
        colors = [0] * self.graph.vertices

        graph = [[0] * self.graph.vertices for _ in range(self.graph.vertices)]

        for i in range(self.graph.vertices):
            for j in range(self.graph.vertices):
                if(self.graph.is_edge(i,j)):
                    graph[i][j] = 1
                    graph[j][i] = 1             #build matrix


        if not self.color_backtrack(graph, colors,0): # call function to assign colors
            return "no solution"
        return colors

class PriorityQueue:
    #class from the teacher's website
    def __init__(self):
        self.__values = {}

    def isEmpty(self):
        return len(self.__values) == 0

    def pop(self):
        topPriority = None
        topObject = None
        for obj in self.__values:
            objPriority = self.__values[obj]
            if topPriority is None or topPriority > objPriority:
                topPriority = objPriority
                topObject = obj
        del self.__values[topObject]
        return topObject

    def add(self, obj, priority):
        self.__values[obj] = priority

    def contains(self, val):
        return val in self.__values



