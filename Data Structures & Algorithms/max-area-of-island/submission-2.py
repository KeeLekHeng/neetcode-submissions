class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0]) 
        maxArea = 0
        visited = set()

        

        def bfs(r, c):
            
            q = deque()
            q.append((r, c))
            area = 0

            while q:
                r, c = q.popleft()
                

                if r < 0 or c < 0 or r >= rows or c >= cols or (r, c) in visited or grid[r][c] == 0:
                    continue

                visited.add((r, c))
                area += 1

                directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
                for dr, dc in directions:
                    q.append((r + dr, c + dc))
            return area



        for r in range(rows):
            for c in range(cols):
                if (r, c) not in visited and grid[r][c] == 1:
                    area = bfs(r, c)
                    maxArea = max(area, maxArea)
        
        return maxArea

        