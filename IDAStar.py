def ida_star(graph, start, goal, heuristic):

    def dfs(current, g_cost, threshold, path):
        f_cost = g_cost + heuristic[current]

        # Prune if limit exceeded
        if f_cost > threshold:
            return f_cost

        path.append(current)

        # Goal check
        if current == goal:
            return path

        min_exceeded = float('inf')

        for neighbor, cost in graph.get(current, []):
            if neighbor not in path:  # avoid cycles
                result = dfs(neighbor, g_cost + cost, threshold, path)

                if isinstance(result, list):
                    return result  # goal found

                if result < min_exceeded:
                    min_exceeded = result

        path.pop()  # backtrack
        return min_exceeded

    threshold = heuristic[start]

    while True:
        path = []
        result = dfs(start, 0, threshold, path)

        if isinstance(result, list):
            return result

        if result == float('inf'):
            return None

        threshold = result


# ---------------- Graph ----------------
graph = {
    'A': [('B', 1), ('C', 2)],
    'B': [('D', 3), ('E', 2)],
    'C': [('D', 1)],
    'D': [],
    'E': [('D', 1)]
}

heuristic = {
    'A': 3,
    'B': 2,
    'C': 1,
    'D': 0,
    'E': 1
}

start_node = 'A'
goal_node = 'D'

path = ida_star(graph, start_node, goal_node, heuristic)

if path:
    print(f"Path found: {' -> '.join(path)}")
else:
    print("No path found.")