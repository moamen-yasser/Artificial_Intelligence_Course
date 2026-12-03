# -----====//   \\====-----
# Dijkstra's Algorithm
# Shortest path in a weighted graph
# -----====\\   //====-----
#
# Section 6 - Informed Search
# Every step: take the unvisited node with the smallest known distance,
# update (relax) the distances of its unvisited neighbours, then mark it
# as visited. At the end, follow the "previous" nodes back from the goal.


# ---== Settings ==---

# 1) The weighted graph (undirected): node -> {neighbour: edge cost}
#
#    Edges: A-B 2, A-C 8, B-C 5, B-D 6, C-D 3,
#           C-E 2, D-E 1, D-F 9, E-F 3
Graph = {
    'A': {'B': 2, 'C': 8},
    'B': {'A': 2, 'C': 5, 'D': 6},
    'C': {'A': 8, 'B': 5, 'D': 3, 'E': 2},
    'D': {'B': 6, 'C': 3, 'E': 1, 'F': 9},
    'E': {'C': 2, 'D': 1, 'F': 3},
    'F': {'D': 9, 'E': 3},
}

# 2) The start node:
start_node = 'A'

# 3) The goal node (the path to it is printed at the end):
goal_node = 'F'

# 4) Print the table after every step? (True / False)
show_steps = True

# ---== End of settings ==---

INF = float('inf')


def show(d):
    """Show a distance: the number, or the infinity sign."""
    return '∞' if d == INF else str(d)


def print_table(distance, previous):
    print('   Node | Shortest distance | Previous node')
    for node in Graph:
        print(f'    {node}   | {show(distance[node]):>17} | {previous[node] or "-":>13}')


def dijkstra(start):
    # Step 0: every distance is infinity, except the start node (0).
    distance = {node: INF for node in Graph}
    previous = {node: None for node in Graph}
    distance[start] = 0

    visited = []
    unvisited = list(Graph)

    if show_steps:
        print('Step 0: Initialization')
        print_table(distance, previous)
        print(f'   Visited: {visited}   Unvisited: {unvisited}\n')

    step = 1
    while unvisited:
        # Pick the unvisited node with the smallest distance.
        current = min(unvisited, key=lambda node: distance[node])
        if distance[current] == INF:
            break                      # the remaining nodes cannot be reached

        if show_steps:
            print(f'Step {step}: current node = {current} (distance {distance[current]})')

        # Relax: try to reach each unvisited neighbour through the current node.
        for neighbour, cost in Graph[current].items():
            if neighbour in visited:
                continue
            new_distance = distance[current] + cost
            if new_distance < distance[neighbour]:
                if show_steps:
                    print(f'   {neighbour}: {distance[current]} + {cost} = {new_distance} '
                          f'< {show(distance[neighbour])}  -> update')
                distance[neighbour] = new_distance
                previous[neighbour] = current
            elif show_steps:
                print(f'   {neighbour}: {distance[current]} + {cost} = {new_distance} '
                      f'is not < {show(distance[neighbour])}  -> keep')

        # Mark the current node as visited.
        unvisited.remove(current)
        visited.append(current)

        if show_steps:
            print_table(distance, previous)
            print(f'   Visited: {visited}   Unvisited: {unvisited}\n')
        step += 1

    return distance, previous


def build_path(previous, goal):
    """Follow the previous nodes back from the goal, then reverse."""
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = previous[node]
    path.reverse()
    return path


distance, previous = dijkstra(start_node)

print('Final table:')
print_table(distance, previous)

if distance[goal_node] == INF:
    print(f'\nThere is no path from {start_node} to {goal_node}.')
else:
    path = build_path(previous, goal_node)
    print(f'\nShortest path from {start_node} to {goal_node}: ' + ' -> '.join(path))
    print(f'Total cost: {distance[goal_node]}')