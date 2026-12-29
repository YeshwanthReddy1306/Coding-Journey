class Solution(object):
    def preorderTraversal(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[int]
        """
        result = []
        stack = [root] if root else []
        while stack:
            node = stack.pop()
            result.append(node.val)
            # Push right first so the left child is visited first
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
        return result
