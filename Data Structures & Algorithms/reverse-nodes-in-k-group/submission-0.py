# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # edge cases and constraints 
        # what if the list if empty 
        # what if k = 0 
        # does the list have to be in ascending order? 

        dummy = ListNode(0, head) 
        # the node before the group 
        groupPrev = dummy 
        # we always save one loop before our loop
        while True:
            # get the kth node from our helper function 
            kth = self.getK(groupPrev, k)
            # we always keep track of one node before our start group 
            if not kth: 
                break 
            # also store what is the next node after the group ends 
            groupNext = kth.next 
            # reverse the group 
            previous = kth.next 
            current = groupPrev.next
            while current != groupNext: 
                temp = current.next # save the next node 
                current.next = previous # reverse the pointer 
                previous = current # move previous forward
                current = temp # move the node forward
            # stores the first node in our group 
            temp = groupPrev.next # keep track of the node after previous 
            # the now last node 
            groupPrev.next = kth # set the old last node to the last node in the kth group 
            groupPrev = temp # the previous node of the next group is = to the first node in the last group 
        
        return dummy.next


    def getK(self, current, k): 
        while current and k > 0: 
            current = current.next 
            k -= 1 
        return current

