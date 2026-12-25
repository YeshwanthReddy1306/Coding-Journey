class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        pos = {v: i for i, v in enumerate(inorder)}
        roots = reversed(postorder)

        def build(lo, hi):
            if lo > hi:
                return None
            root = TreeNode(next(roots))
            mid = pos[root.val]
            root.right = build(mid + 1, hi)  # right first: postorder is read backwards
            root.left = build(lo, mid - 1)
            return root

        return build(0, len(inorder) - 1)
