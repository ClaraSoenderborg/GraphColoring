def color_checker(G, coloring):
    for v, neighbors in G.items():
        c = coloring[v]
        for u in neighbors:
            if coloring[u] == c or coloring[u] == -1:
                return False

    return True