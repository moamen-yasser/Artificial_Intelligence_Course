# -----====//   \\====-----
# Depth First Search / Traversal
#        (DFS / DFT)
# By Dr. Mohammed Kazim
# -----====\\   //====-----
#
# Section 5 - Uninformed Search Strategies
# The frontier is a STACK (LIFO): the node that was added last
# is explored first, so the search goes deep before it goes wide.


# ---== Settings ==---

# 1) The adjacency list of the graph (undirected):
#
#          A
#         /|\
#        / | \
#       B  C  D
#      / \ |
#     E    F
#
GraphVertices = {
    'A': ['B', 'C', 'D'],
    'B': ['A', 'E', 'F'],
    'C': ['A', 'F'],
    'D': ['A'],
    'E': ['B'],
    'F': ['B', 'C'],
}

# 2) The start node:
initial_state = 'A'

# 3) The goal node (optional):
#    Leave it '' to visit all the nodes (traversal).
goal_state = ''
# goal_state = 'F'

# 4) The order of reading adjacent nodes (optional):
#    DirPriority = '' or 'ltr' -> left to right (default)
#    DirPriority = 'rtl'       -> right to left
#    DirPriority = 'alpha'     -> alphabetical
DirPriority = 'alpha'

# ---== End of settings ==---


def DFS(CurrNode):
    """Visit CurrNode, push its unvisited neighbours on the stack,
    then continue with the node on top of the stack."""
    if CurrNode not in visited:
        visited.append(CurrNode)
        # Push the neighbours in reverse order, so the first neighbour
        # ends up on top of the stack and is explored first.
        for adjacent in reversed(GraphVertices[CurrNode]):
            if adjacent not in visited:
                frontier.append(adjacent)      # push: add to the top

    if goal_state != '' and CurrNode == goal_state:
        return                                 # goal reached: stop searching

    if frontier:
        DFS(frontier.pop())                    # pop: take from the top (LIFO)


frontier = []   # nodes generated but not explored yet (the stack)
visited = []    # nodes already visited, in order

DirPriority = DirPriority.lower()
if DirPriority not in ('rtl', 'alpha'):
    DirPriority = 'ltr'                        # default value

if DirPriority == 'rtl':
    for v in GraphVertices:
        GraphVertices[v].reverse()

if DirPriority == 'alpha':
    for v in GraphVertices:
        GraphVertices[v].sort()

DFS(initial_state)

if goal_state == '':
    print("The Depth-First Traversal order of the graph is:")
else:
    print("The Depth-First Search order of the graph is:")

print(' -> '.join(visited))