def color_checker(G, coloring):
    for v, neighbors in enumerate(G):
        c = coloring[v]
        if c == -1:
            return False
        for u in neighbors:
            if coloring[u] == c or coloring[u] == -1:
                return False

    return True