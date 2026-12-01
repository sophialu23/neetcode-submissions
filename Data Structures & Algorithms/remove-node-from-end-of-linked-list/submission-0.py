# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # remove from the end of the list 
        # traverse the list until you 
        # we could reverse the link list and just solve it that way 

        # solution > have a left and right pointer 
        # time complexity of O(n)
        # method is to firstly create a dummy node and assign the left pointer to that 
        # still have the right pointer n length away from left 
        dummy = ListNode(0, head) # value, next pointer 
        left = dummy 
        right = head 
        while n > 0 and right: 
            right = right.next 
            n -= 1 

        while right:
            left = left.next 
            right = right.next 
            
        left.next = left.next.next
        # set the next left node to the next next node
        return dummy.next



        