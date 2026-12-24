for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
    nr, nc = r + dr, c + dc
    if 0 <= nr < rows and 0 <= nc < cols:
        ...   # use the neighbour (nr, nc)