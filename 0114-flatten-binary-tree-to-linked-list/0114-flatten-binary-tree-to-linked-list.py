class Solution(object):
    def flatten(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: None Do not return anything, modify root in-place instead.
        """
        node = root
        while node:
            if node.left:
                # Hang the right subtree off the end of the left subtree,
                # then move the left subtree to the right.
                tail = node.left
                while tail.right:
                    tail = tail.right
                tail.right = node.right
                node.right = node.left
                node.left = None
            node = node.right
