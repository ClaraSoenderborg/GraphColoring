from collections import defaultdict
from collections import deque
from find_faces import find_faces
from color_checker import color_checker
from double_linked_list import *
import sys

# to handle graphs with n >= 2000
sys.setrecursionlimit(10**6)

def parse(input):
    lines = iter(input.splitlines())
        
    # no. of vertices
    n = int(next(lines))

    # planar graph, each vertex maps to an ordered list of neighbour vertices in clockwise order
    G = [-1] * n

    # get next counterclockwise neighbor index from edge
    # nested dicts, will have 2m size each, O(n) 
    ccw_next_index = {}
    cw_next_index = {}

    # get edges for each vertex, enumarated starting at 0 
    for v in range(n):
        neighbors = list(map(int, next(lines).split()))

        ccw_next_index[v] = {}
        cw_next_index[v] = {}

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

    # stack of tuples of Node
    chords = deque() 

    # reference linked list node for each vertex if it is in cycle
    cycle_node = [None] * n

    # add nodes in cycle to cycle_node array. 
    # run once for entire cycle, then only for P (neighbors of vp)
    def update_cycle_nodes(cyc_head):
        current = cyc_head
        while True:
            cycle_node[current.data] = current
            current = current.next
            if current == cyc_head:
                break


    # find chords either for entire cycle (default) or only for new vertices in cycle
    def find_chords(head, stop_vertex = None):
        
        found_chords = set()

        current = head
        while True:
            v = current.data
            l, r = current.prev.data, current.next.data
            u = G[v][cw_next_index[v][l]]

            # go trough all inner neighbors of v
            while True:
                if u == r:
                    break

                # check if neighbor u is in cycle
                if cycle_node[u] is not None: 
                    
                    # check that chord isnt already found
                    if (u, current.data) not in found_chords:
                        chords.append((current, cycle_node[u]))
                        found_chords.add((current.data, u))
                
                u = G[v][cw_next_index[v][u]]
                
            
            current = current.next
            if current == head or current.data == stop_vertex:
                break
        
    # ensure no interior vertices for triangular graphs
    def is_triangle(cyc_head):
        if not cyc_head.is_triangle():
            return False

        current =  cyc_head
        while True:
            v = current.data
            l, r = current.prev.data, current.next.data
            
            if G[v][cw_next_index[v][l]] != r:
                return False
            
            current = current.next
            if current == cyc_head:
                break

        return True

    max_depth = 0

    # 5 list coloring of near-triangular plane graph
    def color(cyc_head, depth=1):

        # for recursion depth analysis
        nonlocal max_depth 
        max_depth = max(max_depth, depth)

        v1 = cyc_head.data
        v2 = cyc_head.prev.data
        
        # base case - triangle
        if is_triangle(cyc_head):
            v3 = cyc_head.next.data

            if coloring[v3] == -1:
                coloring[v3] = next(c for c in L[v3] if c != coloring[v1] and c != coloring[v2])

            return
            
        else:  
            # no chords, do inductive step
            if len(chords) == 0: 
                vp_node = cyc_head.next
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

                update_cycle_nodes(P_head)
                
                # remove vp and update cycle to include vp's neighbours
                replace_node_with_list(vp_node, P_head)

                find_chords(cyc_head, vp_1)
                            
                color(cyc_head, depth + 1)

                # now color vp
                coloring[vp] = next(c for c in [x,y] if c != coloring[vp_1])

                return

            # chord found, split cycle
            else: 
                chord = chords.pop()
                a, b = chord
                
                # split on chord
                right = split_cycle(a, b)

                # color left side of split
                color(cyc_head, depth + 1)

                # right side of split has new nodes for chord vertices, update them before coloring
                cycle_node[a.data] = right
                cycle_node[b.data] = right.prev

                color(right, depth + 1)
                
                return


    _, outer_face = find_faces(G, ccw_next_index)
    print("outer face has length:", len(outer_face))

    cyc_head = list2cycle(outer_face)

    update_cycle_nodes(cyc_head)

    # begin by coloring two vertices on an arbitrary edge in outer cycle
    v1 = cyc_head.data
    v2 = cyc_head.prev.data
    coloring[v1] = next(c for c in L[v1])
    coloring[v2] = next(c for c in L[v2] if c != coloring[v1])

    # build chords stack for initial cycle
    find_chords(cyc_head)

    color(cyc_head)
    return coloring, max_depth

def run(input):
    G, L, cw, ccw = parse(input)
    return solve(G, L, cw, ccw)

if __name__ == "__main__":
    G, L, cw, ccw = parse(sys.stdin.read())
    coloring, depth = solve(G, L, cw, ccw)
    #print(coloring)
    print("max recursion depth was", depth)
    valid = color_checker(G, coloring)
    print("Color validity is", valid)