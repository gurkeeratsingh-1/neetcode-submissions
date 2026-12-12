class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def dfs(r:int, c:int) -> int:
            #change the current index to 0. while at least one of the edges is a 1, run it again. once the while ends, return 1. 
            if (r < 0 or r >= len(grid) or c < 0 or c >= len(grid[r]) or grid[r][c] == "0"):
                return 0
            grid[r][c] = "0"
            dfs(r+1,c)    
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r,c-1)  
        islands = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1":
                    dfs(r,c)
                    islands += 1

        return islands