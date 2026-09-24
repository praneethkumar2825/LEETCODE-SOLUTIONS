class Solution:
    def convertTime(self, current: str, correct: str) -> int:
        h1, m1 = map(int, current.split(":"))
        h2, m2 = map(int, correct.split(":"))

        start = h1 * 60 + m1
        end = h2 * 60 + m2

        diff = end - start
        operations = 0

        for x in [60, 15, 5, 1]:
            operations += diff // x
            diff %= x

        return operations
