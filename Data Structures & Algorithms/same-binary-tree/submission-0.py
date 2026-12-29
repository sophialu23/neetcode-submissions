# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # determine if the trees are the exact same 
        # we can conduct dfs and call a recursive function 
        # time complexity is O(n), worst case is if w have to iterate through each node in each tree 
        # if both trees are empty
        if not p and not q: 
            return True 
        # if one tree is empty and one is not 
        if not p or not q: 
            return False 
        # if the root nodes are not equal 
        if p.val != q.val: 
            return False 
        
        # we check every child node now 
        # both left subtree and both right subtrees 
        return (self.isSameTree(p.left, q.left) and
        self.isSameTree(p.right, q.right))
        
        # each recursive function returns false or true if it returns false, the function stops entirely 
        # if the function returns true, it continues until the end
        


