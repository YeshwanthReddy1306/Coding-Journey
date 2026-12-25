class Solution:
    def sortedListToBST(self, head: Optional[ListNode]) -> Optional[TreeNode]:
        n, node = 0, head
        while node:
            n, node = n + 1, node.next

        def build(size):
            nonlocal head
            if size == 0:
                return None
            left = build(size // 2)
            root = TreeNode(head.val, left)
            head = head.next
            root.right = build(size - size // 2 - 1)
            return root

        return build(n)
