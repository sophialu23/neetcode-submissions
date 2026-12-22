# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        self.best = 0 
        # store the best depth 
        def dfs(node, depth): 
            # depth first search, take it depth and current node 
            if not node: 
                return 
                # if the node has reached the end 
            self.best = max(self.best, depth)
            # the best is always the current best vs the depth were at currently 
            dfs(node.left , depth + 1) # travserse left subtree  
            dfs(node.right, depth + 1) # traverse right subtree 

        dfs(root, 1) # perform dfs on root and depth of root is 1 
        return self.best