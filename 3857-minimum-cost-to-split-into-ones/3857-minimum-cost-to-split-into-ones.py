class Solution:
    def minCost(self, n: int) -> int:
        s=0
        while(n>1):
            n=n-1
            s+=n
        return s
        