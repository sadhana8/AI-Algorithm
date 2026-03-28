from collections import deque

def bfs(graph, start_node):
    visited = set()  # Track visited nodes
    queue = deque([start_node])  # Initialize queue
    visited.add(start_node)

    print("BFS Traversal:", end=" ")

    while queue:
        current = queue.popleft()  # Dequeue
        print(current, end=" ")

        # Visit neighbors
        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    print()


# Graph definition
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F', 'G'],
    'D': ['B'],
    'E': ['B', 'H'],
    'F': ['C'],
    'G': ['C'],
    'H': ['E']
}

start_node = 'A'
bfs(graph, start_node)