class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0]) 
        maxArea = 0
        visited = set()

        def dfs(r, c):
            

            #base case
            if r < 0 or c < 0 or r >= rows or c >= cols or (r, c) in visited or grid[r][c] == 0:
                return 0 

            visited.add((r, c))
            area = 1


            directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]


            for dr, dc in directions:
                row, col = r + dr, c + dc
                area += dfs(row, col)

            return area



        for r in range(rows):
            for c in range(cols):
                if (r, c) not in visited:
                    area = dfs(r, c)
                    maxArea = max(area, maxArea)
        
        return maxArea

        