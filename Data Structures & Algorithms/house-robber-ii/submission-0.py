class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        one, two=0,0

        for i in range(len(nums)-1):
            temp= max(one+nums[i],two)
            one=two
            two=temp
        first=temp
        one, two=0,0
        for i in range(1,len(nums),1):
            temp= max(one+nums[i],two)
            one=two
            two=temp
        return max(first,two)
        