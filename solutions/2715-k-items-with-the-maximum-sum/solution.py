class Solution:
    def kItemsWithMaximumSum(self, numOnes: int, numZeros: int,
                              numNegOnes: int, k: int) -> int:

        take_ones = min(k, numOnes)
        k -= take_ones

        take_zeros = min(k, numZeros)
        k -= take_zeros

        take_neg_ones = k

        return take_ones - take_neg_ones
