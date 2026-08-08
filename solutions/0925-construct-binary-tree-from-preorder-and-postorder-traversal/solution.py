class Solution:
    def constructFromPrePost(self, preorder, postorder):
        pos = {v: i for i, v in enumerate(postorder)}

        def build(pl, pr, ql, qr):
            if pl > pr:
                return None

            root = TreeNode(preorder[pl])
            if pl == pr:
                return root

            left = preorder[pl + 1]
            mid = pos[left]
            size = mid - ql + 1

            root.left = build(pl + 1, pl + size, ql, mid)
            root.right = build(pl + size + 1, pr, mid + 1, qr - 1)

            return root

        return build(0, len(preorder) - 1, 0, len(postorder) - 1)
