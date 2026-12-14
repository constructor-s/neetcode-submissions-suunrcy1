class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        # zero-in-degree queue relaxation
        # Convert to graph with in edges
        graph = {}
        in_degrees = {}

        for y in range(len(matrix)):
            for x in range(len(matrix[y])):
                graph[(y, x)] = []
                in_degrees[(y, x)] = 0

        for y in range(len(matrix)):
            for x in range(len(matrix[y])):
                for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    if (0 <= y + dy < len(matrix) and 
                        0 <= x + dx < len(matrix[0]) and 
                        matrix[y + dy][x + dx] > matrix[y][x]):
                
                        graph[(y, x)].append((y + dy, x + dx))

                        in_degrees[(y + dy, x + dx)] += 1

        from collections import deque

        q = deque()
        for y in range(len(matrix)):
            for x in range(len(matrix[y])):
                if in_degrees[(y, x)] == 0:
                    q.append((y, x))

        depth = 0
        while q:
            depth += 1
            for _ in range(len(q)):
                n = q.popleft()
                for child in graph[n]:
                    in_degrees[child] -= 1
                    if in_degrees[child] == 0:
                        q.append(child)
        
        return depth
