class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        total=0

        m=len(grid)


        for i in range(m):
            for j in range(len(grid[i])-1,-1,-1):
                if grid[i][j]<0:
                    total+=1

                else:
                    break
        return total