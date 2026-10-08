def color_checker(G, coloring):
    for v, neighbors in G.items():
        c = coloring[v]
        for u in neighbors:
            if coloring[u] == c:
                return False

    return True