class Solution:
    def maxWidthOfVerticalArea(self, points: list[list[int]]) -> int:
        points.sort()

        gap=0
        n=len(points)
        for i in range(1,n):
            gap=max((points[i][0])-(points[i-1][0]),gap)


        return gap