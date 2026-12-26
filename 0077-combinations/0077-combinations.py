class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        result=[]


        def bck(start,path):
            if k== len(path):
                result.append(path[:])

            for num in range(start,n+1):

                path.append(num)
                bck(num+1,path)
                path.pop()


        bck(1,[])

        return result