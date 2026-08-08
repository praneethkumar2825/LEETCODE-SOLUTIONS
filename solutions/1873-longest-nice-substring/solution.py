class Solution:
    def longestNiceSubstring(self, s):
        if len(s) < 2:
            return ""

        chars = set(s)

        for i, ch in enumerate(s):
            # Check whether both uppercase and lowercase exist
            if ch.swapcase() not in chars:
                left = self.longestNiceSubstring(s[:i])
                right = self.longestNiceSubstring(s[i + 1:])

                # If equal length, choose the earlier one → left
                if len(left) >= len(right):
                    return left
                else:
                    return right

        # Every character has both cases
        return s
