# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # traverse down the left tree and right tree and keep track of the height 
        # if the heights is greater than 1 then return False 
        # we have to check at every node and not jusf the root node, what if its imbalanced halfway through the tree? 
        # depth first search > looking at heights 
        # global to this class, used so we can call functions within it. 
        self.balanced = True  
        def dfs(node): 
            if not node: 
                return 0 
            left = dfs(node.left)  
            right = dfs(node.right)
            difference  = max(left, right) - min(left, right)
            if difference > 1: 
                self.balanced = False 
            # we have to return a value back to its parent 
            # return the max height back to its parent so we can keep track of the longest side up to the root
            return 1 + max(left, right)
        dfs(root)
        return self.balanced