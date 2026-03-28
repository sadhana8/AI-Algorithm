import heapq

class Node:
    def __init__(self, name, node_type, heuristic):
        self.name = name
        self.node_type = node_type  # 'OR', 'AND', or 'LEAF'
        self.heuristic = heuristic
        self.children = []
        self.cost = float('inf')
        self.solved = False
        self.parents = []

    def __lt__(self, other):
        return self.cost < other.cost


def propagate(node, open_list):
    for parent in node.parents:
        heapq.heappush(open_list, (parent.cost, parent))


def ao_star(root, all_nodes):
    open_list = []

    # Initialize costs
    for node in all_nodes:
        if node.node_type == 'LEAF':
            node.cost = 0
            node.solved = True
        else:
            node.cost = node.heuristic

        heapq.heappush(open_list, (node.cost, node))

    while open_list:
        current_cost, current = heapq.heappop(open_list)

        if current.solved:
            continue

        old_cost = current.cost

        # OR node
        if current.node_type == 'OR':
            best_child, edge_cost = min(
                current.children,
                key=lambda x: x[0].cost + x[1]
            )

            current.cost = best_child.cost + edge_cost
            current.solved = best_child.solved

        # AND node
        elif current.node_type == 'AND':
            current.cost = sum(child.cost + edge_cost for child, edge_cost in current.children)
            current.solved = all(child.solved for child, _ in current.children)

        # If updated, propagate changes
        if current.cost != old_cost:
            propagate(current, open_list)

        print(f"Node {current.name} updated cost = {current.cost}, solved = {current.solved}")

        if current == root and current.solved:
            break

    return root.cost if root.solved else None


# ---------------- Example Graph ----------------
A = Node('A', 'OR', 7)
B = Node('B', 'AND', 6)
C = Node('C', 'OR', 5)
D = Node('D', 'LEAF', 3)
E = Node('E', 'LEAF', 2)

A.children = [(B, 1), (C, 2)]
B.children = [(D, 3), (E, 4)]
C.children = [(E, 1)]

# Parent links
B.parents = [A]
C.parents = [A]
D.parents = [B]
E.parents = [B, C]

all_nodes = [A, B, C, D, E]

# Solve
optimal_cost = ao_star(A, all_nodes)

print(f"\nOptimal cost to solve root node: {optimal_cost}")