from collections import defaultdict
from collections import deque
import sys
from .find_faces_v1 import find_faces
from .color_checker_v1 import color_checker

sys.setrecursionlimit(10**5)

def parse(input):
    lines = iter(input.splitlines())

    # no. of vertices
    n = int(next(lines))

    # planar graph, each vertex maps to an ordered list of neighbour vertices in clockwise order
    G = {}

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
    L = {}
    for v in range(n):
        L[v] = set(map(int, next(lines).split()))

    return G, L, cw_next_index, ccw_next_index

def solve(G, L, cw_next_index, ccw_next_index):
    n = len(G)

    # final coloring
    coloring = [-1] * n

    faces, outer_face = find_faces(G, ccw_next_index)


    def find_chord(C):
        for i, v in enumerate(C):
            l = C[(i + 1) % len(C)]
            r = C[(i - 1) % len(C)]
            for u in G[v]:
                if u in C and u != l and u != r:
                    return v, u
        return None
            
    def split_on_chord(C, chord): 
        min_i, max_i = sorted(C.index(v) for v in chord)

        C1 = C[:min_i+1] + C[max_i:]
        C2 = C[min_i:max_i+1]
        return C1, C2

    def find_vs(C):
        for i, v1 in enumerate(C):
            v2 = C[(i-1) % len(C)]
            vp = C[(i+1) % len(C)]
            vp_1 = C[(i+2) % len(C)]

            if coloring[v1] != -1 and coloring[v2] != -1:
                return v1, v2, vp, vp_1
        return None
        
    def is_triangle(C):
        if len(C) != 3:
            return False

        C_set = set(C)

        for f in faces:
            if len(f) == 3 and set(f) == C_set:
                return True

        return False


    # takes cycle, chords in cycle
    def color(C):

        # base case - triangle
        if is_triangle(C):
                    
            order = []
            for v in C:
                if coloring[v] != -1:
                    order.append(v)

            order.extend(v for v in C if v not in order)

            v1, v2, v3 = order
                
            if coloring[v1] == -1:
                coloring[v1] = next(c for c in L[v1])

            if coloring[v2] == -1:
                coloring[v2] = next(c for c in L[v2] if c != coloring[v1])

            if coloring[v3] == -1:
                coloring[v3] = next(c for c in L[v3] if c != coloring[v1] and c != coloring[v2])

            return
            
        else: 

            chord = find_chord(C)

            if chord is None:
                # find v1, v2, vp and vp-1
                vs = find_vs(C)

                # if no vertices are already colored, then choose vs here
                if vs is None:
                    vs = C[0], C[-1], C[1], C[2]
                    coloring[C[0]] = next(c for c in L[C[0]])
                    coloring[C[-1]] = next(c for c in L[C[-1]] if c != coloring[C[0]])

                v1, v2, vp, vp_1 = vs


                # build P (path of clockwise neighbors of vp from v1 to vp-1)
                P = [v1]
                u = G[vp][cw_next_index[vp][v1]]
                while(True):
                    P.append(u)
                    if u == vp_1:
                        break
                    u = G[vp][cw_next_index[vp][u]]

                L[vp] = L[vp] - {coloring[v1]}

                [x, y] = list(L[vp])[:2]

                for u in P:
                    if u != v1 and u != vp_1:
                        L[u] = L[u] - {x, y}

                vp_i = C.index(vp)
                C_prime = C[:vp_i-1] + P + C[vp_i + 2:]
                color(C_prime)

                # now color vp
                coloring[vp] = next(c for c in [x,y] if c != coloring[vp_1])

                return

            else: 
                # split on chord
                C1, C2 = split_on_chord(C, chord)
                color(C1)
                color(C2)
                return
        
            
    color(outer_face)
    return coloring


def run(input):
    G, L, cw, ccw = parse(input)
    return solve(G, L, cw, ccw)

if __name__ == "__main__":
    G, L, cw, ccw = parse(sys.stdin.read())
    coloring = solve(G, L, cw, ccw)
    print(coloring)
    valid = color_checker(G, coloring)
    print("Color validity is", valid)
