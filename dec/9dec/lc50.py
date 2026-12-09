class Solution:
    def myPow(self, x: float, n: int) -> float:
        def pow(x,n):
            if n == 0:
                return 1
            if n == 1:
                return x
            p = pow(x,n//2)
            if n %2 == 0:
                return p * p
            return x * p * p
        x =  pow(x,abs(n))
        return x if n > 0 else 1/x