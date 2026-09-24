import heapq

class Solution:
    def maximizeSum(self, nums: List[int], k: int) -> int:
        nums = [-x for x in nums]
        heapq.heapify(nums)

        score = 0

        for _ in range(k):
            m = -heapq.heappop(nums)
            score += m
            heapq.heappush(nums, -(m + 1))

        return score
