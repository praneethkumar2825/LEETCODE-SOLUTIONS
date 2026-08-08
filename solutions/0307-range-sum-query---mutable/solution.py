class NumArray:
    def __init__(self, nums):
        self.n = len(nums)
        self.nums = nums[:]
        self.bit = [0] * (self.n + 1)

        for i, num in enumerate(nums):
            self._add(i + 1, num)

    def _add(self, i, val):
        while i <= self.n:
            self.bit[i] += val
            i += i & -i

    def update(self, index, val):
        diff = val - self.nums[index]
        self.nums[index] = val
        self._add(index + 1, diff)

    def _sum(self, i):
        total = 0
        while i:
            total += self.bit[i]
            i -= i & -i
        return total

    def sumRange(self, left, right):
        return self._sum(right + 1) - self._sum(left)
