class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        arr=[]

        nums.sort(reverse=True)
        a,b=0,0
        while nums:
            a=nums.pop()
            b=nums.pop()

            arr.append(b)
            arr.append(a)

        return arr