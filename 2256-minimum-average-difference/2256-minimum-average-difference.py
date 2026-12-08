class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        a=[]
        b=[]
        n=len(nums)
        s=0
        for i in range(len(nums)):
            s+=nums[i]
            avg=s//(i+1)
            a.append(avg)
        s1=0
        c=0
        for i in range(len(nums)-1,-1,-1):
            b.append((s1))
            s1+=nums[i]
        c=1
        for i in range(1,len(b)):
            b[i]=b[i]//c
            c+=1
        b=list(reversed(b))
        for i in range(len(a)):
            a[i]=abs(a[i]-b[i])
        m=10**6
        index=-1
        for i in range(len(a)):
            if a[i]<m:
                m=a[i]
                index=i
        return index