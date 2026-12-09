class Solution:
    def mySqrt(self, x: int) -> int:
        if x == 0 or x == 1:
            return x
        if x == 2:
            return 1
        l = 0
        r = x-1
        while r > l:
            m = (l + r) // 2
            if m * m == x:
                return m
            if m * m < x:
                l = m+1
            else:
                r = m
        return l - 1