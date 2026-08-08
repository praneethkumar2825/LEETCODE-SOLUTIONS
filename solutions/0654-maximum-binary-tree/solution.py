class Solution:
    def constructMaximumBinaryTree(self, nums: list[int]):
        if not nums:
            return None

        m = max(nums)
        i = nums.index(m)

        root = TreeNode(m)
        root.left = self.constructMaximumBinaryTree(nums[:i])
        root.right = self.constructMaximumBinaryTree(nums[i + 1:])

        return root
