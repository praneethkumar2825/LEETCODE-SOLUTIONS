class Solution:
    def beautifulArray(self, n):
        if n == 1:
            return [1]

        prev = self.beautifulArray((n + 1) // 2)

        ans = []

        # Generate odd numbers
        for x in prev:
            odd = 2 * x - 1
            if odd <= n:
                ans.append(odd)

        # Generate even numbers
        for x in prev:
            even = 2 * x
            if even <= n:
                ans.append(even)

        return ans
