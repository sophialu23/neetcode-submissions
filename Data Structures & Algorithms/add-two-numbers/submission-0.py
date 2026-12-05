# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # solution: we have to create a new linked list first 
        # and then for each node we have to find the value of the first and second linked list

        # clarifying questions, is l1 and l2 always = 
        # could it be possible to have negative numbers 

        # pass 1: iterate through all the values in list 1 and store them in a hashmap 
        current1 = l1 
        l1_values = {} 
        count = 0 
        while current1: 
            l1_values[count] = current1.val
            current1 = current1.next 
            count += 1 
        len1 = count 
        
        # pass 2: iterate through all the values in list 2 and store them in a hashmap 
        current2 = l2
        l2_values = {} 
        count = 0 
        while current2: 
            l2_values[count] = current2.val
            current2 = current2.next 
            count += 1 
        len2 = count
        
        # we have to consider carrying over as well if the number is greater than 10 
        dummy = ListNode(0)     
        current = dummy
        carry = 0 
        count = 0 
        while count < max(len1, len2) or carry: 
            n1 = l1_values.get(count, 0)
            n2 = l2_values.get(count, 0)
            total = n1 + n2 + carry
            carry = total // 10 
            next_node = total %10
            current.next = ListNode(next_node)
            current = current.next 
            count += 1 
        
        return dummy.next
            
