class Solution:
    def secondHighest(self, s: str) -> int:
        arr=[]


        unique=set()
        digit="1234567890"
        for ch in s:
            if ch  in digit and ch not in unique:
                arr.append(ch)
                unique.add(ch)


        arr.sort(reverse=True)

        if len(arr)>1:
            return int(arr[1])
        else:
            return -1