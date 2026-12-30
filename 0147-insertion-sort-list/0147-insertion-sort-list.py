# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def insertionSortList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        dummy = ListNode(0)
        dummy.next = head
        last = head  # last node of the sorted part
        while last and last.next:
            curr = last.next
            if curr.val >= last.val:
                last = curr
                continue
            # Unlink curr and insert it at the right place in the sorted part
            last.next = curr.next
            prev = dummy
            while prev.next.val <= curr.val:
                prev = prev.next
            curr.next = prev.next
            prev.next = curr
        return dummy.next
