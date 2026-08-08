class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        def solve(l, r):
            if r - l < k:
                return 0

            freq = {}
            for i in range(l, r):
                freq[s[i]] = freq.get(s[i], 0) + 1

            for i in range(l, r):
                if freq[s[i]] < k:
                    return max(solve(l, i), solve(i + 1, r))

            return r - l

        return solve(0, len(s))
        
