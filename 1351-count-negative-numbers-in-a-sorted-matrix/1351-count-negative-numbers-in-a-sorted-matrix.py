class Solution:
    def countNegatives(self, grid: list[list[int]]) -> int:
        total=0

        
        # we can do it with 2 loops because its constrants are limited but to make it optimal we can jsut check every elemtn form back in each row if it is not negative then the further will also be not so skip that row

        i,j=len(grid)-1,0


        while i>=0 and j<len(grid[0]):
            if grid[i][j]<0:
                total+=len(grid[0])-j

                i-=1

            else:
                j+=1

        return total