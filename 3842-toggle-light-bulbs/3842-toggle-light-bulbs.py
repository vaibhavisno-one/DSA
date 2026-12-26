class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        count={}
        on=[]
        for bulb in bulbs:
            count[bulb]=count.get(bulb,0)+1

        for key in count:
            if count[key]%2!=0:
                on.append(key)

        return sorted(on)    