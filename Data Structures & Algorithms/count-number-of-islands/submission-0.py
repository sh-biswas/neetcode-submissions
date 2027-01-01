class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # need to scan entire grid to get clusters, but without tracking which ones were already visited, we will recount many nodes - need to track which ones were visited

        rows, cols = len(grid), len(grid[0])
        count = 0
        visited = set()
        def dfs(row, col):
            if row < 0 or row >= rows or col < 0 or col >= cols:
                return
            if grid[row][col] == "0" or (row,col) in visited:
                return
            visited.add((row, col))
            dfs(row+1, col)
            dfs(row - 1, col)
            dfs(row, col + 1)
            dfs(row, col - 1)
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r,c) not in visited:
                    count += 1
                    dfs(r, c)
        return count