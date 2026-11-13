import graph_tool.all as gt
from scipy.spatial import ConvexHull, Delaunay
import numpy as np
import matplotlib.pyplot as plt
from generate_triangulation import print_graph

if __name__ == "__main__":
    V = int(input())

    xs = []
    ys = []
    radius = 100
    rotation = np.random.uniform(0, 2 * np.pi)

    for i in range(V):
        angle = rotation + 2 * np.pi * i / V
        xs.append(radius * np.cos(angle))
        ys.append(radius * np.sin(angle))

    #plt.scatter(xs,ys)
    #plt.show()

    coords = np.stack((xs, ys), axis=-1)
    tri = Delaunay(coords, qhull_options="QJ")

    assert len(tri.convex_hull) == V                   

    print(V)
    indptr, indices = tri.vertex_neighbor_vertices
    for v in range(V):
        neighbors = indices[indptr[v]:indptr[v+1]].tolist()
        #sort in clockwise order
        neighbors.sort(key=lambda u: -np.arctan2(coords[u,1]-coords[v,1], coords[u,0]-coords[v,0]))
        print(*neighbors)

    colors = [1, 2, 3, 4, 5]
    for v in range(V):
        print(*colors)
    # g = gt.Graph(directed=False)

    # for a, b, c in tri.simplices:
    #     g.add_edge(a,b)
    #     g.add_edge(a,c)
    #     g.add_edge(b,c)

    # g = gt.extract_largest_component(g, prune=True)

    # planar, embedding = gt.is_planar(g, embedding=True)
    # assert planar 

    #print_graph(g, embedding)


