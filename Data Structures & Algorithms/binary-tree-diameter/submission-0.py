# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # edge cases and constraints 
        # time complexity is O(n)
        # space complexity could be O(logn) for balanced tree or O(n) for not balanced.  
        # returns the height
        # creating an instance in this class so we can access
        self.result = 0
        def dfs(current): 
            if not current:
                return 0 

            # calls the recursive function on its left and right side 
            left = dfs(current.left)
            right = dfs(current.right)
            # adds the two sides together 
            self.result = max(self.result, left+right)
            # gets the height from left right and its parent node 
            return 1 + max(left, right)
        # call the recursive function 
        dfs(root)
        return self.result
