class Solution:
    def findMin(self, nums: list[int]) -> int:
        # WE CAN just do binary search to find the minimum it takes O(log N)

        ans=nums[0]
        left,right=0,len(nums)-1

        while left<right:
            
            ans=min(ans,nums[left])

            mid=(left+right)//2

            if nums[mid]>nums[-1]:
                left=mid+1
            else:
                right=mid

        return nums[left]

