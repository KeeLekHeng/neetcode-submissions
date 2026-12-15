class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows, cols = len(grid), len(grid[0])

        
        
        def bfs(r, c):
            q = deque()
            q.append((r, c))
            steps = -1

            while q:
                steps += 1
                for i in range(len(q)):
                    r, c = q.popleft()

                    if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == -1 :
                        continue
                    
                    if steps > 0 and grid[r][c] <= steps:
                        continue
                    grid[r][c] = steps

                    directions = [[1, 0],[-1, 0], [0, -1], [0, 1]]
                    for dr, dc in directions:
                        q.append((r + dr, c + dc))
                    

        

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    bfs(r, c)
        
