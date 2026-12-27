class Solution:
    def maxCoins(self, piles: list[int]) -> int:
        piles.sort()
        q=deque(piles)
        total=0
        while q:
            a=q.pop()
            m=q.pop()
            b=q.popleft()

            total+=m

        return total
