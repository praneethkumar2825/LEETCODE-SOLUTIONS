class Solution:
    def diStringMatch(self, s: str) -> List[int]:
        n = len(s)
        result = []
        stack = []

        for i in range(n + 1):
            stack.append(i)

            if i == n or s[i] == 'I':
                while stack:
                    result.append(stack.pop())

        return result
