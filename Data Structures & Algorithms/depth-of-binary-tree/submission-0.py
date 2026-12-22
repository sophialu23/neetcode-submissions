# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # base case, there are no nodes in the tree 
        # this method of traversing the tree is called bottom up 
        # where we keep track of everything starting at the bottom and working our way up 
        if not root: 
            return 0 

        left = self.maxDepth(root.left)
        right = self.maxDepth(root.right)

        # we return 1 + to account for the root node we started at 
        return 1+ max(left, right)