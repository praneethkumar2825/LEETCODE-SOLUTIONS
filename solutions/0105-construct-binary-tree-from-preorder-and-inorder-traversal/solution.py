class Solution:
    def buildTree(self, preorder, inorder):
        pos = {v: i for i, v in enumerate(inorder)}
        p = 0

        def build(l, r):
            nonlocal p
            if l > r:
                return None

            root = TreeNode(preorder[p])
            p += 1
            mid = pos[root.val]

            root.left = build(l, mid - 1)
            root.right = build(mid + 1, r)

            return root

        return build(0, len(inorder) - 1)
