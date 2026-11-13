from collections import defaultdict
from collections import deque
import sys
from .find_faces import find_faces
from .double_linked_list import *

sys.setrecursionlimit(10**6)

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

    chords = deque() 

    faces, outer_face = find_faces(G, ccw_next_index)

    # find chords either for entire cycle (default) or only for new vertices in cycle
    def find_chords(cyc, stop_vertex = None):

        found_chords = set()

        head = cyc.head
        current = head
        while True:
            v = current.data
            l, r = current.prev.data, current.next.data
            u = G[v][cw_next_index[v][l]]

            # go trough all inner neighbors of v
            while True:
                if u == r:
                    break
                
                if u in cyc:
                    if (u, current.data) not in found_chords:
                        # chord isnt already found
                        chords.append((current.data, u))
                        found_chords.add((current.data, u))
                
                u = G[v][cw_next_index[v][u]]
                
            
            current = current.next
            if current == head or current.data == stop_vertex:
                break
        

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
            # no chords, do inductive step
            if len(chords) == 0: 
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

                find_chords(cyc, vp_1)

                            
                color(cyc)

                # now color vp
                coloring[vp] = next(c for c in [x,y] if c != coloring[vp_1])

                return

            # chord found, split cycle
            else: 
                chord = chords.pop()
                
                # split on chord
                left, right = cyc.split(chord)
                
                color(left)
                color(right)
                
                return
            
    cycle = list2cycle(outer_face)

    # begin by coloring two vertices on an arbitrary edge in outer cycle
    v1 = cycle.head.data
    v2 = cycle.head.prev.data
    coloring[v1] = next(c for c in L[v1])
    coloring[v2] = next(c for c in L[v2] if c != coloring[v1])

    # build chords stack for initial cycle
    find_chords(cycle)

    color(cycle)
    return coloring

def run(input):
    G, L, cw, ccw = parse(input)
    return solve(G, L, cw, ccw)

if __name__ == "__main__":
    G, L, cw, ccw = parse(sys.stdin.read())
    coloring = solve(G, L, cw, ccw)
    print(coloring)