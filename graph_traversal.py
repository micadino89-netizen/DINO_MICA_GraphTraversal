from collections import deque


class Graph:
    def __init__(self, V):
        self.__V = V
        self.__adj = []
        for _ in range(V):
            self.__adj.append([])

    def addEdge(self, u, v):
        self.__adj[u].append(v)
        self.__adj[v].append(u)

    def neighbors(self, u):
        return self.__adj[u]

    def vertexCount(self):
        return self.__V

    def printAdjacency(self):
        for u in range(self.__V):
            print(f"{u}: {self.neighbors(u)}")

    def dfsFrom(self, start):
        visited = [False] * self.__V
        order = []
        self.__dfsHelper(start, visited, order)
        print("Recursive DFS:", order)
        return order

    def __dfsHelper(self, u, visited, order):
        visited[u] = True
        order.append(u)
        for v in self.neighbors(u):
            if not visited[v]:
                self.__dfsHelper(v, visited, order)

    def dfsIterative(self, start):
        visited = [False] * self.__V
        stack = [start]
        order = []
        while stack:
            u = stack.pop()
            if visited[u]:
                continue
            visited[u] = True
            order.append(u)
            for v in reversed(self.neighbors(u)):
                if not visited[v]:
                    stack.append(v)
        print("Iterative DFS:", order)
        return order

    def bfs(self, start):
        visited = [False] * self.__V
        distance = [-1] * self.__V
        parent = [-1] * self.__V

        visited[start] = True
        distance[start] = 0
        queue = deque([start])
        order = []

        while queue:
            u = queue.popleft()
            order.append(u)
            for v in self.neighbors(u):
                if not visited[v]:
                    visited[v] = True
                    distance[v] = distance[u] + 1
                    parent[v] = u
                    queue.append(v)

        print("BFS order:", order)
        print("Distances:", distance)
        print("Parents  :", parent)
        return order, distance, parent

    def countComponents(self):
        visited = [False] * self.__V
        count = 0
        for s in range(self.__V):
            if not visited[s]:
                count += 1
                stack = [s]
                while stack:
                    u = stack.pop()
                    if visited[u]:
                        continue
                    visited[u] = True
                    for v in self.neighbors(u):
                        if not visited[v]:
                            stack.append(v)
        return count

    def isBipartite(self):
        color = [-1] * self.__V
        for s in range(self.__V):
            if color[s] != -1:
                continue
            color[s] = 0
            queue = deque([s])
            while queue:
                u = queue.popleft()
                for v in self.neighbors(u):
                    if color[v] == -1:
                        color[v] = 1 - color[u]
                        queue.append(v)
                    elif color[v] == color[u]:
                        return False
        return True


def main():
    edges = [(0, 1), (0, 3), (1, 2), (1, 4), (2, 5), (3, 4), (4, 6), (5, 6)]
    g = Graph(7)
    for u, v in edges:
        g.addEdge(u, v)

    print("--- Test A: adjacency list ---")
    g.printAdjacency()

    print("\n--- Part 3: Recursive DFS ---")
    g.dfsFrom(0)

    print("\n--- Part 4: Iterative DFS ---")
    g.dfsIterative(0)

    print("\n--- Part 5: BFS ---")
    g.bfs(0)

    print("\n--- Extras ---")
    print("Connected components:", g.countComponents())
    print("Bipartite:", g.isBipartite())


if __name__ == "__main__":
    main()
      
