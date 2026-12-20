class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n=len(nums)
        stk = []
        res =[0]*n
        for j in range(n-2,-1,-1):
            stk.append(nums[j])
        for i in range(n-1,-1,-1):
            while stk and stk[-1]<=nums[i]:
                stk.pop()
            if len(stk)==0:
                res[i]=-1
            else:
                res[i]=stk[-1]
            stk.append(nums[i])
        return res