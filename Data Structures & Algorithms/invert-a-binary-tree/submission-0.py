# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # recursively look at all its children and invert 
        if not root: # check if the root is null or not 
            return None 
        temp = root.left # keep track of root.left
        root.left = root.right # set root.left to root.right
        root.right = temp # set root.right to root.left
 
        self.invertTree(root.left) # call the function on root.left 
        self.invertTree(root.right) # call the function on root.right
        return root # return the root node 
