# AO*

class Graph:

    def __init__(self, graph, H, startNode):
        self.graph = graph
        self.H = H
        self.start = startNode
        self.parent = {}
        self.status = {}
        self.solutionGraph = {}

    def applyAOStar(self):
        self.aoStar(self.start, False)

    def getNeighbors(self, v):
        return self.graph.get(v, '')

    def getStatus(self, v):
        return self.status.get(v, 0)

    def setStatus(self, v, val):
        self.status[v] = val

    def getHeuristicNodeValue(self, n):
        return self.H.get(n)

    def setHeuristicNodeValue(self, n, val):
        self.H[n] = val

    def printSolution(self):
        print('For Solution Graph, Traverse the graph from the start Node: ', self.start)
        print('*' * 58)
        print(self.solutionGraph)
        print('*' * 58)

    def computeMinCostChildNodes(self, v):
        minCost = 0
        costToChildNodeListDist = {}
        costToChildNodeListDist[minCost] = []

        flag = True

        for nodeInfoTupleList in self.getNeighbors(v):
            cost = 0
            nodeList = []
            for c, weight in nodeInfoTupleList:
                cost = cost + self.getHeuristicNodeValue(c) + weight
                nodeList.append(c)

            if flag == True:
                minCost = cost
                costToChildNodeListDist[minCost] = nodeList
                flag = False

            else:
                if minCost > cost:
                    minCost = cost
                    costToChildNodeListDist[minCost] = nodeList

        return minCost, costToChildNodeListDist[minCost]

    def aoStar(self, v, backTracking):
        print('Heuristic Values: ', self.H)
        print('Solution Graph: ', self.solutionGraph)
        print('Processing Node: ', v)
        print('-' * 58)

        if self.getStatus(v) >= 0:
            minCost, childNodeList = self.computeMinCostChildNodes(v)
            self.setHeuristicNodeValue(v, minCost)
            self.setStatus(v, len(childNodeList))

        solved = True

        for childNode in childNodeList:
            self.parent[childNode] = v
            if self.getStatus(childNode) != -1:
                solved = False

        if solved == True:
            self.setStatus(v, -1)
            self.solutionGraph[v] = childNodeList

        if v != self.start:
            self.aoStar(self.parent[v], True)

        if backTracking == False:
            for childNode in childNodeList:
                self.setStatus(childNode, 0)
                self.aoStar(childNode, False)


h1 = {'A': 1, 'B': 6, 'C': 12, 'D': 10, 'E': 4, 'F': 4, 'G': 5, 'H': 7}
graph1 = {
    'A': [[('B', 1), ('C', 1)], [('D', 1)]],
    'B': [[('G', 1)], [('H', 1)]],
    'D': [[('E', 1), ('F', 1)]]
}
G1 = Graph(graph1, h1, 'A')
G1.applyAOStar()
G1.printSolution()