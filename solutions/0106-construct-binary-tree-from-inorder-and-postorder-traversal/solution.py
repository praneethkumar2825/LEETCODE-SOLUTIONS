class Solution:
    def buildTree(self, inorder, postorder):
        pos = {v: i for i, v in enumerate(inorder)}
        p = len(postorder) - 1

        def build(l, r):
            nonlocal p
            if l > r:
                return None

            root = TreeNode(postorder[p])
            p -= 1
            mid = pos[root.val]

            root.right = build(mid + 1, r)
            root.left = build(l, mid - 1)

            return root

        return build(0, len(inorder) - 1)
