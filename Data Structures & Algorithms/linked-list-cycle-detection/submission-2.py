# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # we can go about this in 2 ways: 
        # 1. use a hash table and track what nodes were seen. We hash the node references and not the values so that last_seen nodes are the actual repeated nodes - would be O(n) time but also O(n) space
        # 2. we can use a slow and fast pointer, where the fast one traverses 2 nodes at a time and the slow one does only one. if the slow one catches up to the fast, there is a cycle; if not, there isn't one - O(n) time and O(1) space
        slow = head
        fast = slow
        index = 0

        while fast and fast.next:
            if slow == fast and index != 0:
                return True
            slow = slow.next
            fast = fast.next.next
            index += 1
        return False