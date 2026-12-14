class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        if not matrix or not matrix[0]: 
            return 0
        cache = [[None for col in row] for row in matrix]
        longest_path = 0
        for y in range(len(matrix)):
            for x in range(len(matrix[0])):
                longest_path = max(self.longest(matrix, y, x, cache), longest_path)
        return longest_path

    def longest(self, matrix: List[List[int]], y: int, x: int, cache: List[List[Optional[int]]]) -> int:
        if cache[y][x] is not None:
            return cache[y][x]
        # Collect neighbors
        children = []
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            if (0 <= y + dy < len(matrix) and 
                0 <= x + dx < len(matrix[0]) and 
                matrix[y + dy][x + dx] > matrix[y][x]):
                children.append((y + dy, x + dx))
        if not children:
            cache[y][x] = 1
            return 1
        depths = [self.longest(matrix, y_, x_, cache) for y_, x_ in children]
        cache[y][x] = 1 + max(depths)
        return 1 + max(depths)
