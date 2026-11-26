# -----====//   \\====-----
# Breadth First Search / Traversal
#        (BFS / BFT)
# By Dr. Mohammed Kazim
# -----====\\   //====-----
#
# Section 5 - Uninformed Search Strategies
# The frontier is a QUEUE (FIFO): the node that was added first
# is explored first, so the graph is visited level by level.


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
DirPriority = ''

# ---== End of settings ==---


def BFS(CurrNode):
    """Visit CurrNode, add its unvisited neighbours to the back of the
    queue, then continue with the node at the front of the queue."""
    if CurrNode not in visited:
        visited.append(CurrNode)
        for adjacent in GraphVertices[CurrNode]:
            if adjacent not in visited:
                frontier.append(adjacent)      # enqueue: add to the back

    if goal_state != '' and CurrNode == goal_state:
        return                                 # goal reached: stop searching

    if frontier:
        BFS(frontier.pop(0))                   # dequeue: take from the front (FIFO)


frontier = []   # nodes generated but not explored yet (the queue)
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

BFS(initial_state)

if goal_state == '':
    print("The Breadth-First Traversal order of the graph is:")
else:
    print("The Breadth-First Search order of the graph is:")

print(' -> '.join(visited))