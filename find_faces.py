
# time complexity
# - building ccw_next_index takes 2m, which is O(n)
# - actual algorithm iterates through all edges twice. Also 2m, which is O(n)
#
# this equals linear running time

from collections import defaultdict

# no. of vertices
n = int(input())

# no. of edges
m = int(input())

# planar graph, each vertex maps to an ordered list of neighbour vertices in clockwise order
G = {}

# get next counterclockwise neighbor index from edge 
ccw_next_index = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))

# get edges
for v in range(n):
    neighbors = list(map(int, input().split()))

    for i, u in enumerate(neighbors):
        ccw_next_index[v][u] = (i - 1) % len(neighbors)
    
    G[v] = neighbors

f

faces = []

used_edges = set()

for v, neighbors in G.items():
    for u in neighbors:    
        face = [v]
        
        prev = v
        current = u
        while(current != v):
            if (prev, current) in used_edges: # half-edge has already been seen and used
                break
            
            used_edges.add((prev,current))
            face.append(current)
            
            # find next neighbor in counter-clockwise order
            # next_index = (G[current].index(prev) - 1) % len(G[current])
            next_index = ccw_next_index[current][prev]

            prev = current
            current = G[current][next_index]

        # add face to faces
        if (current == v):
            faces.append(face)

print(faces)
print("outer face: ", max(faces, key=len))