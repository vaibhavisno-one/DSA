class Solution:
    def findMin(self, nums: list[int]) -> int:


        # here we can just first het hmap for all nums and get unique items adn then make an arr for bs
        # but this not optimal looping ofr hmap is just O(N) I could have done min() only 
        

        # to solve this i can just put an extra condition where i am checking that the right is equal to mid if yes then  decrease my right by 1  because it is sorted  arr so same num can be on both ends
        
        left,right=0,len(nums)-1
        
        while(left<right):
            mid=(left+right)//2

            if nums[mid]>nums[right]:
                left=mid+1
            elif nums[mid]<nums[right]:
                right=mid
            else:
                right-=1
            
        return nums[left]