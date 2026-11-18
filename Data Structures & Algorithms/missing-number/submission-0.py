class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        res=0

        for i in range(len(nums)):
            res= res^ (i+1)
            res=res^ nums[i]

        return res
        