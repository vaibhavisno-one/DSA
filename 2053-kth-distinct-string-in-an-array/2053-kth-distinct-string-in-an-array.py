class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        ht={}
        for s in arr:
            ht[s]=ht.get(s,0)+1

        for key,v in ht.items():
            if v==1:
                k-=1
            

                if k==0:
                    return key
        return ""
