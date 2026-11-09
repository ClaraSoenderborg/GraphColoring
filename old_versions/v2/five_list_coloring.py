from collections import defaultdict
from collections import deque
import sys
from .find_faces import find_faces
from .double_linked_list import *

sys.setrecursionlimit(10**5)

def parse(input):
    lines = iter(input.splitlines())

    # no. of vertices
    n = int(next(lines))

    # planar graph, each vertex maps to an ordered list of neighbour vertices in clockwise order
    G = [-1] * n

    # get next counterclockwise neighbor index from edge 
    ccw_next_index = defaultdict(lambda: defaultdict(int))
    cw_next_index = defaultdict(lambda: defaultdict(int))

    # get edges for each vertex, enumarated starting at 0 
    for v in range(n):
        neighbors = list(map(int, next(lines).split()))

        for i, u in enumerate(neighbors):
            ccw_next_index[v][u] = (i - 1) % len(neighbors)
            cw_next_index[v][u] = (i + 1) % len(neighbors)
        
        G[v] = neighbors
    
    # color list L 
    L = [0] * n
    for v in range(n):
        L[v] = list(map(int, next(lines).split()))

    return G, L, cw_next_index, ccw_next_index

def solve(G, L, cw_next_index, ccw_next_index):
    n = len(G)
    
    # final coloring
    coloring = [-1] * n

    _, outer_face = find_faces(G, ccw_next_index)


    def find_chord(cyc):
        for v, node in cyc.nodes.items():
            l, r = node.prev.data, node.next.data
            for u in G[v]:
                if u in cyc and u != l and u != r:
                    return v, u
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
    def color(cyc):

        v1 = cyc.head.data
        v2 = cyc.head.prev.data
        
        # base case - triangle
        if is_triangle(cyc):
            v3 = cyc.head.next.data

            if coloring[v3] == -1:
                coloring[v3] = next(c for c in L[v3] if c != coloring[v1] and c != coloring[v2])

            return
            
        else:  

            chord = find_chord(cyc)
            

            if chord is None:
                # find v1, v2, vp and vp-1
                
                vp_node = cyc.nodes[v1].next
                vp = vp_node.data
                
                vp_1 = vp_node.next.data

                if coloring[v1] in L[vp]: L[vp].remove(coloring[v1])
                
                [x, y] = L[vp][:2]

                # build P (path of clockwise neighbors of vp from v1 to vp-1)
                P_head = None
                u = G[vp][cw_next_index[vp][v1]]
                while(True):
                    if u == vp_1:
                        break
                    
                    P_head = insert_at_end(P_head, u)

                    # update color list of neighbor to vp
                    if x in L[u]: L[u].remove(x)
                    if y in L[u]: L[u].remove(y)
                    
                    u = G[vp][cw_next_index[vp][u]]

                # remove vp and update cycle to include vp's neighbours
                cyc.replace(vp, P_head)
                
                color(cyc)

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
                
                c1.head = c1.nodes[v1]
                color(c1)

                a, b = chord
                a_node, b_node = c2.nodes[a], c2.nodes[b]
                c2.head = b_node if a_node.next == b_node else a_node

                color(c2)
                
                return
            
    cycle = list2cycle(outer_face)

    # begin by coloring two vertices on an arbitrary edge in outer cycle
    v1 = cycle.head.data
    v2 = cycle.head.prev.data
    coloring[v1] = next(c for c in L[v1])
    coloring[v2] = next(c for c in L[v2] if c != coloring[v1])
                
    color(cycle)
    return coloring

def run(input):
    G, L, cw, ccw = parse(input)
    return solve(G, L, cw, ccw)

if __name__ == "__main__":
    G, L, cw, ccw = parse(sys.stdin.read())
    coloring = solve(G, L, cw, ccw)
    print(coloring)