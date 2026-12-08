class Solution:
    def waysToSplitArray(self, nums: list[int]) -> int:
        a=[]
        b=[]
        s,s1=0,0
        for i in range(len(nums)):
            s+=nums[i]
            a.append(s)
        for i in range(len(nums)-1,-1,-1):
            s1+=nums[i]
            b.append(s1)
        b=list(reversed(b))
        c=0
        for i in range(len(a)-1):
            if a[i]>=b[i+1]:
                c+=1
        return c