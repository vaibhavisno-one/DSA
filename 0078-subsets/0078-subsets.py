class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result=[]

        def bck(index,path):
            if index==len(nums):
                result.append(path[:])

                return

            # path 1 ---include the number

            path.append(nums[index])
            bck(index+1,path)
            path.pop()

            # path 2 --- exclude teh number

            bck(index+1,path)


        bck(0,[])

        return result