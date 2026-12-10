class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        if len(nums) > 0:
            for i in nums:
                if nums.count(i) == 1:
                    return i
