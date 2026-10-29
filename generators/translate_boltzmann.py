import graph_tool.all as gt

g = gt.Graph(directed=False)

# skip first line in boltzmann raw output
input()

while True:
    v, u = map(int, input().split())
    if v == 0 and u == 0: break
    g.add_edge(v - 1, u - 1)

print(g.num_vertices())

gt.make_maximal_planar(g)
planar, embedding = gt.is_planar(g, embedding=True)
assert planar 
assert 3 * g.num_vertices() - 6 == g.num_edges()


# planar_pos = gt.planar_layout(g)

# gt.graph_draw(g, pos=planar_pos, output="graph_drawings/output.svg")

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