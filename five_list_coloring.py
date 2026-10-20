from collections import defaultdict
from collections import deque
from find_faces import find_faces
from color_checker import color_checker
from double_linked_list import *

# no. of vertices
n = int(input())

# planar graph, each vertex maps to an ordered list of neighbour vertices in clockwise order
G = {}

# get next counterclockwise neighbor index from edge 
ccw_next_index = defaultdict(lambda: defaultdict(int))
cw_next_index = defaultdict(lambda: defaultdict(int))

# get edges for each vertex, enumarated starting at 0 
for v in range(n):
    neighbors = list(map(int, input().split()))

    for i, u in enumerate(neighbors):
        ccw_next_index[v][u] = (i - 1) % len(neighbors)
        cw_next_index[v][u] = (i + 1) % len(neighbors)
    
    G[v] = neighbors

faces, outer_face = find_faces(G, ccw_next_index)

print("outer face", outer_face)


# color list L 
L = {}
for v in range(n):
    L[v] = set(map(int, input().split()))

# final coloring
coloring = [-1] * n


def find_chord(cyc):
    for v, node in cyc.nodes.items():
        l, r = node.prev.data, node.next.data
        for u in G[v]:
            if u in cyc and u != l and u != r:
                return v, u
    return None



def find_vs(head):
    current = head
    while True:
        v1 = current.data
        v2 = current.prev.data
        vp = current.next.data
        vp_1 = current.next.next.data
        
        if coloring[v1] != -1 and coloring[v2] != -1:
            return v1, v2, vp, vp_1
        
        current = current.next
        if current == head:
            break
    
    return None

    
def is_triangle(cyc):
    if len(cyc) > 3:
        return False

    for v, node in cyc.nodes.items():
        l, r = node.prev.data, node.next.data
        
        if G[v][cw_next_index[v][l]] != r:
            return False

    return True


# takes cycle, chords in cycle
def color(cyc, v1, v2):
    global coloring
    global L
    
    # base case - triangle
    if is_triangle(cyc):
        v3 = None
        if v1 is None and v2 is None:
            v1 = cyc.head.data     
            v2 = cyc.head.next.data
            v3 = cyc.head.next.next.data
        else:  
            current = cyc.head
            while True:
                if current.data != v1 and current.data != v2:
                    v3 = current.data
                current = current.next
                if current == cyc.head:
                    break
            
        if coloring[v1] == -1:
            coloring[v1] = next(c for c in L[v1])

        if coloring[v2] == -1:
            coloring[v2] = next(c for c in L[v2] if c != coloring[v1])

        if coloring[v3] == -1:
            coloring[v3] = next(c for c in L[v3] if c != coloring[v1] and c != coloring[v2])

        return
        
    else:  

        chord = find_chord(cyc)
        

        if chord is None:
            # find v1, v2, vp and vp-1
            vp = vp_1 = None
            if v1 is None and v2 is None:
                v1 = cyc.head.data
                v2 = cyc.head.prev.data
                coloring[v1] = next(c for c in L[v1])
                coloring[v2] = next(c for c in L[v2] if c != coloring[v1])

            vp_node = cyc.nodes[v1].next
            vp = vp_node.data
            
            vp_1 = vp_node.next.data

            L[vp] = L[vp] - {coloring[v1]}
            
            [x, y] = list(L[vp])[:2]

            # build P (path of clockwise neighbors of vp from v1 to vp-1)
            P_head = None
            u = G[vp][cw_next_index[vp][v1]]
            while(True):
                if u == vp_1:
                    break
                
                P_head = insert_at_end(P_head, u)

                # update color list of neighbor to vp
                L[u] = L[u] - {x, y}
                
                u = G[vp][cw_next_index[vp][u]]


            cyc.replace(vp, P_head)
            color(cyc, v1, v2)

            # now color vp
            coloring[vp] = next(c for c in [x,y] if c != coloring[vp_1])

            return

        else: 
            # split on chord
            cyc1, cyc2 = cyc.split(chord)

            # find which cycle v1 and v2 exist on
            if v1 in cyc2.nodes.keys() and v2 in cyc2.nodes.keys():
                c1, c2 = cyc2, cyc1
            else: 
                c1, c2 = cyc1, cyc2

            color(c1, v1, v2)

            a, b = chord
            if c2.nodes[a].next == c2.nodes[b]:
                color(c2, b, a)
            else:
                color(c2, a, b)
            
            return
        

            
color(list2cycle(outer_face), None, None)
print(coloring)

valid = color_checker(G, coloring)
print("color validity is", valid)