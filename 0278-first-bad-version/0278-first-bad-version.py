# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        # so the if the n is 1

        if n==1:
            return n
        # implement binary searchto check the bad versions 

        left,right=1,n

        while left<right:
            mid=(left+right)//2

            if isBadVersion(mid):
                right=mid
            else:
                left=mid+1

        return left
            