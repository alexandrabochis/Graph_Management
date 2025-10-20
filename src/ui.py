import os


class UI:
    def __init__(self, service):
        self.service = service


    def nr_vertices(self):
        print(self.service.get_nr_vertices())
    def parse_vertices(self):
        vertices = self.service.print_all()
        for line in vertices:
            print(line)

    def is_edge(self):
        i = input('Vertex 1 >> ')
        j = input('Vertex 2 >> ')
        try:
            i = int(i)
            j = int(j)
        except: raise ValueError('Vertices must be integers')

        if self.service.check_edge(i,j):
            print("There is an edge")
        else: print("No edge from", i, "to", j)

    def din_dout(self):
        try:
            vertex = int(input("Enter vertex number: "))
        except:raise ValueError("Vertex must be an integer")

        in_degree, out_degree = self.service.get_degree(vertex)
        if(in_degree == -1 and out_degree == -1):
            print("Invalid vertex")
        else: print("In degree: ", in_degree, " in degree: ", out_degree)

    def out_edges(self):
        try:
            vertex = int(input("Enter vertex number: "))
        except:raise ValueError("Vertex must be an integer")

        res = self.service.out_edges(vertex)

        if (res == [-1]):
            print("Invalid vertex")
        elif (res == []): print("No edges")
        else:
            print("Outbound edges of vertex", vertex, ":")
            for v in res:
                print(vertex, "-", v)

    def in_edges(self):
        try:
            vertex = int(input("Enter vertex number: "))
        except:raise ValueError("Vertex must be an integer")

        res = self.service.in_edges(vertex)

        if (res == [-1]):
            print("Invalid vertex")
        elif (res == []):
            print("No edges")
        else:
            print("Inbound edges of vertex", vertex, ":")
            for v in res:
                print(v, "-", vertex)

    def get_cost(self):
        i = input('Vertex 1 >> ')
        j = input('Vertex 2 >> ')
        try:
            i = int(i)
            j = int(j)
        except:
            raise ValueError('Vertices must be integers')

        res = self.service.check_edge(i, j)

        if not res:
            print("No edge from", i, "to", j)
        else:
            cost = self.service.get_cost(i,j)
            print(cost)


    def graph_is_copied(self):
        f = self.service.repo.filename
        return(f[0] =='C' and f[1] =='o' and f[2] =='p' and f[3] =='y')

    def add_vertex(self):
        if self.graph_is_copied():
            try:
                v = int(input("Enter vertex number to add: "))
                if v < 0:
                    raise ValueError("Vertex number must be non-negative")
                self.service.add_vertex(v)
                print(f"Vertex {v} added")
            except ValueError as e:
                print(f"Error: {str(e)}")
        else:
            print("Copy the graph first and change the file")

    def remove_vertex(self):
        if self.graph_is_copied():
            try:
                v = int(input("Enter vertex number to remove: "))
                if v < 0:
                    raise ValueError("Vertex number must be non-negative")
                self.service.remove_vertex(v)
                print(f"Vertex {v} removed")
            except ValueError as e:
                print(f"Error: {str(e)}")
        else:
            print("Copy the graph first and change the file")
    def add_edge(self):
        if(not self.graph_is_copied()):
            raise ValueError("Copy the graph first and change the file")
        i = input("Starting vertex>> ")
        j = input("End vertex>> ")
        cost = input("Cost>> ")
        try:
            i=int(i)
            j=int(j)
            cost = int(cost)
        except:
            raise ValueError('Vertices must be integers')

        self.service.add_edge(i,j, cost)
        print("Edge added")

    def remove_edge(self):
        if (not self.graph_is_copied()):
            raise ValueError("Copy the graph first and change the file")
        i = input("Starting vertex>> ")
        j = input("End vertex>> ")
        try:
            i = int(i)
            j = int(j)
        except:
            raise ValueError('Vertices must be integers')

        print(self.service.remove_edge(i, j))

    def modify_edge(self):
        if (not self.graph_is_copied()):
            raise ValueError("Copy the graph first and change the file")
        i = input("Starting vertex>> ")
        j = input("End vertex>> ")
        cost = input("New cost>> ")
        try:
            i = int(i)
            j = int(j)
            cost = int(cost)
        except:
            raise ValueError('Vertices must be integers')

        print(self.service.modify_edge(i, j, cost))


    def copy_graph(self):
        print(self.service.copy_graph())


    def random_graph(self):
        vertices = input("How many vertices do you want>> ")
        edges = input("How many edges do you want>> ")
        filename = input("Filename>> ")
        try:
            vertices = int(vertices)
            edges = int(edges)
        except: raise ValueError('Please enter integers')

        self.service.random_graph(vertices, edges, filename)
        print("Graph generated")

    def change_file(self):
        while True:
            file = input("Enter the file path: ")
            if os.path.isfile(file):
                self.service.repo.filename = file
                return
            else:
                print("Invalid file path. Please try again.")

    def connex_comp(self):
        # read graph normally and work only with dout then prints connex components as required in a new file

        self.service.get_components()

    def dijkstra_ui(self):
        v1 = input("Vertex 1>> ")
        v2 = input("Vertex 2>> ")
        try:
            v1 = int(v1)
            v2 = int(v2)
        except:
            raise ValueError('Please enter integers')
        dist, path = self.service.dijkstra_s(v1, v2)
        if(v1 not in dist or dist[v1]==0 or path == []): print(f"No path from {v1} to {v2}")
        else:
            print(dist[v1])
            print(path)

    def show_topological_sort(self):
        topo_sort = self.service.get_topological_sort()
        if topo_sort==[] : print("Input graph is not a DAG")
        else : print(topo_sort)

    def get_max_cost(self):
        v1 = input("Vertex 1>> ")
        v2 = input("Vertex 2>> ")
        try:
            v1 = int(v1)
            v2 = int(v2)
        except:
            raise ValueError('Please enter integers')
        cost, path = self.service.get_max_cost(v1, v2)

        print(cost)
        print(path)

    def color(self):
        print(self.service.color())


    @staticmethod
    def menu():
        print("-----------------------------------------------")
        print("1: Nr of vertices")
        print("2: Print vertices")
        print("3: Check if is an edge")
        print("4: Get the in degree and out degree")
        print("5: Print out edges")
        print("6: Print in edges")
        print("7: Get cost")
        print("8: Add vertex")
        print("9: Remove vertex")
        print("10: Add edge")
        print("11: Remove edge")
        print("12: Modify cost of an edge")
        print("13: Copy graph")
        print("14: Create a random graph")
        print("15. Change file")
        print("16. Find the connected components of a graph using BFS")
        print("17. Find a lowest cost walk between two vertices")
        print("18. Find a topologival sorting order")
        print("19. Find max cost path")
        print("20. Find a vertex coloring with minimum number of colors")

        print("0: exit")
        print('-----------------------------------------------')

    def run(self):

        commands = {
            1: self.nr_vertices,
            2: self.parse_vertices,
            3: self.is_edge,
            4: self.din_dout,
            5: self.out_edges,
            6: self.in_edges,
            7: self.get_cost,
            8: self.add_vertex,
            9: self.remove_vertex,
            10: self.add_edge,
            11: self.remove_edge,
            12: self.modify_edge,
            13: self.copy_graph,
            14: self.random_graph,
            15: self.change_file,
            16: self.connex_comp,
            17: self.dijkstra_ui,
            18: self.show_topological_sort,
            19: self.get_max_cost,
            20: self.color
        }

        while True:
            self.menu()
            command = input("> ")
            try:
                command = int(command)
                if command == 0:
                    return
                if command in commands:
                    try:
                        #self.service.read_graph()
                        commands[command]()
                    except Exception as e:
                        print(e)
                else: raise ValueError
            except: print("invalid command")







'''
get the number of vertices;
parse (iterate) the set of vertices;
given two vertices, find out whether there is an edge from the first one to the second one, and retrieve the Edge_id if there is an edge (the latter is not required if an edge is represented simply as a pair of vertex identifiers);
get the in degree and the out degree of a specified vertex;
parse (iterate) the set of outbound edges of a specified vertex (that is, provide an iterator). For each outbound edge, the iterator shall provide the Edge_id of the curren edge (or the target vertex, if no Edge_id is used).
parse the set of inbound edges of a specified vertex (as above);
get the endpoints of an edge specified by an Edge_id (if applicable);
retrieve or modify the information (the integer) attached to a specified edge.
The graph shall be modifiable: it shall be possible to add and remove an edge, and to add and remove a vertex. Think about what should happen with the properties of existing edges and with the identification of remaining vertices. You may use an abstract Vertex_id instead of an int in order to identify vertices; in this case, provide a way of iterating the vertices of the graph.
The graph shall be copyable, that is, it should be possible to make an exact copy of a graph, so that the original can be then modified independently of its copy. Think about the desirable behaviour of an Edge_property attached to the original graph, when a copy is made.
Read the graph from a text file (as an external function); see the format below.
Write the graph from a text file (as an external function); see the format below.
Create a random graph with specified number of vertices and of edges (as an external function).
'''