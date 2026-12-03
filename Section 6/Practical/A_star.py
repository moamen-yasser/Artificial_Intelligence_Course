# -----====//   \\====-----
# A* Search Algorithm
# Shortest path on a 2D grid with the Manhattan distance heuristic
# -----====\\   //====-----
#
# Section 6 - Informed Search
# Every node gets three numbers:
#   g = cost from the start to the node
#   h = estimated cost from the node to the goal (Manhattan distance)
#   f = g + h
# A* always expands the open node with the smallest f.
# Ties: the smallest h wins; if h is also equal, the node added first wins.

import heapq


# ---== Settings ==---

# 1) The grid: S = start, G = goal, # = obstacle, . = free cell
#    Rows are numbered 0-3 from the top, columns 0-4 from the left.
grid = [
    "S..#.",
    ".#.#.",
    ".#...",
    "..#.G",
]

# 2) Movement order: up, right, down, left. Every move costs 1.
moves = [(-1, 0, 'up'), (0, 1, 'right'), (1, 0, 'down'), (0, -1, 'left')]
move_cost = 1

# 3) Print every expansion? (True / False)
show_steps = True

# ---== End of settings ==---

rows, cols = len(grid), len(grid[0])
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == 'S':
            start = (r, c)
        elif grid[r][c] == 'G':
            goal = (r, c)


def h(node):
    """Manhattan distance from node to the goal: |x1 - x2| + |y1 - y2|."""
    return abs(node[0] - goal[0]) + abs(node[1] - goal[1])


def fmt(node):
    return f'({node[0]},{node[1]})'


def a_star():
    g = {start: 0}
    came_from = {}
    closed = []
    order = 0                                  # insertion counter, for ties
    open_heap = [(h(start), h(start), order, start)]   # (f, h, order, node)
    open_info = {start: (0, h(start), h(start))}       # node -> [g, h, f]

    if show_steps:
        print(f'Initialization: {fmt(start)} g=0 h={h(start)} f={h(start)}')
        print(f'   Open: {{ {fmt(start)}: [0,{h(start)},{h(start)}] }}\n')

    step = 1
    while open_heap:
        f_cur, h_cur, _, current = heapq.heappop(open_heap)
        if current in closed:
            continue                           # an older, worse copy: skip it
        del open_info[current]

        if show_steps:
            print(f'Expand {step}: {fmt(current)} [g={g[current]}, h={h_cur}, f={f_cur}]')

        if current == goal:
            if show_steps:
                print('   Goal reached\n')
            return came_from, g, closed, open_info

        closed.append(current)

        for dr, dc, name in moves:
            nb = (current[0] + dr, current[1] + dc)
            if not (0 <= nb[0] < rows and 0 <= nb[1] < cols):
                status = 'out of bounds'
            elif grid[nb[0]][nb[1]] == '#':
                status = 'obstacle'
            elif nb in closed:
                status = 'closed'
            else:
                new_g = g[current] + move_cost
                if nb not in g or new_g < g[nb]:
                    g[nb] = new_g
                    came_from[nb] = current
                    order += 1
                    f_nb = new_g + h(nb)
                    heapq.heappush(open_heap, (f_nb, h(nb), order, nb))
                    open_info[nb] = (new_g, h(nb), f_nb)
                    status = f'valid -> g={new_g}, h={h(nb)}, f={f_nb}'
                else:
                    status = 'already in open with a better or equal g'
            if show_steps:
                print(f'   {name:>5} {fmt(nb)}: {status}')

        if show_steps:
            items = '; '.join(f'{fmt(n)}: [{v[0]},{v[1]},{v[2]}]' for n, v in open_info.items())
            print(f'   Open:   {{ {items} }}')
            print(f'   Closed: {{ {"; ".join(fmt(n) for n in closed)} }}\n')
        step += 1

    return None, g, closed, open_info


came_from, g, closed, open_info = a_star()

if came_from is None:
    print('No path to the goal.')
else:
    # Reconstruct the path by following came_from back from the goal.
    path = [goal]
    while path[-1] != start:
        path.append(came_from[path[-1]])
    path.reverse()

    print('Final path:')
    print(' -> '.join(fmt(n) for n in path))
    print(f'Total cost (path length) = g(G) = {g[goal]} moves\n')

    # Draw the grid: arrows = final path, o = still in open, # = obstacle.
    arrows = {(0, 1): '→', (0, -1): '←', (1, 0): '↓', (-1, 0): '↑'}
    drawing = [[('#' if ch == '#' else ' ') for ch in row] for row in grid]
    for a, b in zip(path, path[1:]):
        drawing[a[0]][a[1]] = arrows[(b[0] - a[0], b[1] - a[1])]
    for n in open_info:
        drawing[n[0]][n[1]] = 'o'
    drawing[start[0]][start[1]] = 'S'
    drawing[goal[0]][goal[1]] = 'G'
    for row in drawing:
        print(' '.join(row))
    print('\n→ ↓ : final path    o : in open (seen, not expanded)    # : obstacle')