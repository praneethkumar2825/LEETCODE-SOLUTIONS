class Solution:
    def countElements(self, nums: list[int], k: int) -> int:
        if k == 0:
            return len(nums)

        nums.sort()
        limit = nums[-k]
        count = 0

        for x in nums:
            if x < limit:
                count += 1

        return count
