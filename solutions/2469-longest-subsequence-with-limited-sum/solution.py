class Solution:
    def answerQueries(self, nums: List[int], queries: List[int]) -> List[int]:
        nums.sort()

        prefix = []
        total = 0

        for num in nums:
            total += num
            prefix.append(total)

        answer = []

        for q in queries:
            count = 0

            for i in range(len(prefix)):
                if prefix[i] <= q:
                    count += 1
                else:
                    break

            answer.append(count)

        return answer
