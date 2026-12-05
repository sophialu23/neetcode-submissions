class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # step 1: edge cases and constraints 
        # nums is empty 
        
        # clarifying questions 
        # can any of the numbers be negative 
        
        # solution: we could input the numbers in a set 
        
        seen = set() 
        for i in nums: 
            if i in seen: 
                return i 
            seen.add(i)
