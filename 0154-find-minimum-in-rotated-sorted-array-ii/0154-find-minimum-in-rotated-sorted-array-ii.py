class Solution:
    def findMin(self, nums: list[int]) -> int:


        # here we can just first het hmap for all nums and get unique items adn then make an arr for bs
        r={}
        arr=[]
        for num in nums:
            r[num]=r.get(num,0)+1

        for k,v in r.items():
            arr.append(k)

        left,right=0,len(arr)-1

        while(left<right):
            mid=(left+right)//2

            if arr[mid]>arr[right]:
                left=mid+1
            else:
                right=mid
            
        return arr[left]