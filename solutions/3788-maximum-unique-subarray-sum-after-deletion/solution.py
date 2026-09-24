class Solution:
    def maxSum(self, nums: List[int]) -> int:
        unique = set(nums)

        positive = [x for x in unique if x > 0]

        if positive:
            return sum(positive)

        return max(nums)
