class Graph:
    def __init__(self, n):
        self.M = [[0] * n for _ in range(n)]

    def insertEdge(self, s, t):
        if s < len(self.M) and t < len(self.M):
            self.M[s][t] = 1
            self.M[t][s] = 1

    def delEdge(self, s, t):
        if s < len(self.M) and t < len(self.M):
            self.M[s][t] = 0
            self.M[t][s] = 0

    def countEdge(self):
        c = 0
        for i in range(len(self.M)):
            c += sum(self.M[i])
        return c // 2  # Each edge is counted twice

    def display(self):
        for row in self.M:
            print(row)

if __name__ == "__main__":
    g = Graph(5)
    g.insertEdge(0, 1)
    g.insertEdge(0, 4)
    g.insertEdge(1, 4)
    g.insertEdge(1, 3)
    g.insertEdge(3, 4)

    print("Graph adjacency matrix:")
    g.display()

    print("Total edges in the graph:", g.countEdge())

    g.delEdge(1, 4)
    print("Graph adjacency matrix after deleting edge (1, 4):")
    g.display()

    print("Total edges in the graph after deletion:", g.countEdge())
