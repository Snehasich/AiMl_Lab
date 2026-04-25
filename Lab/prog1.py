# A* Algorithm

def astaralgo(start_node, stop_node):
    open_set = {start_node}             # nodes to explore (like a priority queue, but here a set)
    closed_set = set()                  # already visited nodes
    g = {}                              # stores cost from start node to each node
    parents = {}                        # keeps track of path (who led to whom)
    g[start_node] = 0                   # Cost to reach start node = 0
    parents[start_node] = start_node    # Parent of start node = itself (starting point)
    while len(open_set) > 0:            # Loop runs until there are no nodes left to explore.
        n = None
        for v in open_set:
            if n is None or g[v] + h(v) < g[n] + h(n):
                n = v
        if n is None:
            print("No path exists")
            return None
        if n == stop_node:      # If current node is the goal → reconstruct path
            path = []
            while parents[n] != n:
                path.append(n)
                n = parents[n]
            path.append(start_node)     # Builds path from goal → start
            path.reverse()              # Then reverses it to correct order
            print("Path found:", path)
            return path
        for (m, weight) in get_neighbours(n):       # m → neighbor node, weight → cost to move from n → m
            if m not in open_set and m not in closed_set:
                open_set.add(m)                 # Add new node to open set
                parents[m] = n                  # Set parent (for path tracking)
                g[m] = g[n] + weight            # Calculate cost
            else:
                if g[m] > g[n] + weight:        # If a shorter path is found:
                    g[m] = g[n] + weight        # Update cost and parent
                    parents[m] = n

                    if m in closed_set:         # If node was already explored but now has a better path: → move it back to open set
                        closed_set.remove(m)
                        open_set.add(m)

        open_set.remove(n)
        closed_set.add(n)

    print("No path exists")
    return None

def get_neighbours(v):
    return graph_nodes.get(v, [])

def h(n):
    hdist = {
        'A': 10,
        'B': 8,
        'C': 5,
        'D': 7,
        'E': 3,
        'F': 6,
        'G': 5,
        'H': 3,
        'I': 1,
        'J': 0,
    }
    return hdist[n]

graph_nodes = {
    'A': [('B', 6), ('F', 3)],
    'B': [('C', 3), ('D', 2)],
    'C': [('D', 1), ('E', 5)],
    'D': [('C', 1), ('E', 8)],
    'E': [('I', 5), ('J', 5)],
    'F': [('G', 1), ('H', 7)],
    'G': [('I', 3)],
    'H': [('I', 2)],
    'I': [('E', 5), ('J', 3)],
}
astaralgo('A','J')