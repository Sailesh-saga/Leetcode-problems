class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        if len(nums)==3:
            return 0
        else:
            nums=sorted(nums)
            a=nums[2:]
            b=nums[:len(nums)-2]
            c=nums[1:len(nums)-1]
            return min(abs(a[0]-a[len(a)-1]),abs(b[0]-b[len(b)-1]),abs(c[0]-c[len(c)-1]))
