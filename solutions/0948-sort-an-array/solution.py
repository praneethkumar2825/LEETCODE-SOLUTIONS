class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        def merge_sort(a):
            if len(a) <= 1:
                return a

            mid = len(a) // 2
            left = merge_sort(a[:mid])
            right = merge_sort(a[mid:])
            res = []
            i = j = 0

            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    res.append(left[i])
                    i += 1
                else:
                    res.append(right[j])
                    j += 1

            return res + left[i:] + right[j:]

        return merge_sort(nums)
