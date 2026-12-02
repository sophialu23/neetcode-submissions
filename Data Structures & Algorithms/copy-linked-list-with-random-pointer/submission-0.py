"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # goal of this problem is to create a deep copy of this list with two pointers, one to next and one to a random node 
        # create a two path algoritm where 
        # 1. we make copies of all the old nodes and we create a hashmap where we map the new node to where the random pointer should point to
        # 2. link the actual linked list using the hashmap and return 


        # the old nodes carry all its orginal pointers so when we create a hashmap we can still access those pointers and refer to them as we create our deep copy. 
        old_to_copy = { None: None}
        current = head
        # this loop maps the old node to the copy node 
        while current: 
            # create a clone of the orginal node 
            copy = Node(current.val)
            # map the old node to the copy of the node 
            old_to_copy[current] = copy
            current = current.next

        current = head 
        # we set the pointers of the
        while current: 
            copy = old_to_copy[current]
            # what if current.next is null, we set that to none 
            copy.next = old_to_copy[current.next]
            copy.random = old_to_copy[current.random]
            current = current.next

    
        return old_to_copy[head]



