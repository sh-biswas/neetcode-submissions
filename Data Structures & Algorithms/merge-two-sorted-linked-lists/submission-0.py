# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        mergedHead = None
        # determine the head
        if list1 and list2:
            if list1.val <= list2.val:
                mergedHead = list1 
                list1 = list1.next
            else:
                mergedHead = list2
                list2 = list2.next
            curr = mergedHead
        elif list1 or list2:
            if list1:
                return list1
            else:
                return list2
        else:
            return mergedHead
        
        # iterate
        while list1 and list2:
            if list1.val <= list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next
            curr = curr.next
        
        if list1:
            curr.next = list1
        else:
            curr.next = list2
        
        return mergedHead