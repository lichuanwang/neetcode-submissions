import functools
class Solution:
    def rob(self, nums: List[int]) -> int:
        @functools.cache
        def helper(index, curmax):
            if not nums: return 0;
            if index < 0:
                return curmax
            first = 0
            second = 0
            first += helper(index - 1, curmax)
            second += helper(index - 2, curmax + nums[index])
            return max(first, second)
        
        return helper(len(nums) - 1, 0)
        