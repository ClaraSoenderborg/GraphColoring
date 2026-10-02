from collections import defaultdict
from find_faces import find_faces

# no. of vertices
n = int(input())

# no. of edges
m = int(input())

# planar graph, each vertex maps to an ordered list of neighbour vertices in clockwise order
G = {}

# get next counterclockwise neighbor index from edge 
ccw_next_index = defaultdict(lambda: defaultdict(int))

# get edges for each vertex, enumarated starting at 0 
for v in range(n):
    neighbors = list(map(int, input().split()))

    for i, u in enumerate(neighbors):
        ccw_next_index[v][u] = (i - 1) % len(neighbors)
    
    G[v] = neighbors

print(find_faces(G, ccw_next_index))

# get colors 