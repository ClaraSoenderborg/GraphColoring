import graph_tool.all as gt
import numpy as np




def print_graph(g, embedding):
    print(g.num_vertices())

    edge_by_index = {
        int(g.edge_index[e]): e
        for e in g.edges()
    }

    G = [[] for _ in range(g.num_vertices())]

    for v in g.vertices():
        for edge_index in embedding[v]:  # clockwise order
            e = edge_by_index[int(edge_index)]
            neighbor = e.target() if e.source() == v else e.source()
            G[int(v)].append(int(neighbor))
        print(*G[int(v)])

    colors = [1, 2, 3, 4, 5]
    for v in range(g.num_vertices()):
        print(*colors)

if __name__ == "__main__":
    V = int(input())

    xs = np.random.randint(0, 100_000, V)
    ys = np.random.randint(0, 100_000, V)

    coords = np.stack((xs, ys), axis=-1)

    g, pos = gt.triangulation(coords, type="delaunay")

    g = gt.extract_largest_component(g, prune=True)

    # uncomment to make triangular 
    #gt.make_maximal_planar(g)

    # uncomment to draw
    #pos = gt.planar_layout(g)
    #gt.graph_draw(g, pos=pos, output="graph_drawings/output.svg")

    planar, embedding = gt.is_planar(g, embedding=True)
    assert planar 
    print_graph(g, embedding)
