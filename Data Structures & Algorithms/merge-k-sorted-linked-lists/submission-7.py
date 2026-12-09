# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
       # edge cases and constraints: 
       # what if the lists are empty

       # clarifying questions: 
       # could the numbers in the list be negative 
       # what is the maximum possible number of lists we could have 

       # solution: we could store all of the lists in a hashmap 
       # the key would be the value at the node 
       # the value would be the number of times that number appears across all the lists 
       # after we iterate through all lists 
       # we store iterate through the hashmap from lowest number to highest until the value at that key is = 0 
       
       # time complexity of this solution would be O(Nlogn)
       # the time to iterate through all the nodes in each list is O(N)
       # time complexity to sort the hashmap in ascending order is O(nlogn)
       # the difference between default dict and {} is that default dict initializes the value even when it does not exist yet 

        count = defaultdict(int)
        # we must set up what type of default dict we want

        for node in lists: 
            while node: 
                count[node.val] += 1 
                node = node.next
        # sort the hashmap in ascending order 
        # we cant use the .sort() method on a hashmap 
        sorted_values = sorted(count.keys())

        # create a dummy node to begin the hashmap 
        dummy =  ListNode(0)
        current = dummy
        for node in sorted_values: 
            while count[node] > 0: 
                current.next = ListNode(node) 
                current = current.next 
                count[node] -= 1 

        return dummy.next
