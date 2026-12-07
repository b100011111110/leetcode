class Solution:
    def minIncrements(self, n: int, cost: List[int]) -> int:
        c = 0
        def traverse(i,mx):
            nonlocal c,cost
            if mx < i:
                return 0
            l = traverse(2*i,mx)
            r = traverse(2*i+1,mx)
            c += abs(l-r)
            return max(l,r) + cost[i-1]
        traverse(1,len(cost))
        return c