# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # brute force: we could check every single node in the root and chcek if they are equal. 
        # we will check things recursively 
        # time complexity is O(n)
        # we will create a helper function called same tree 
        # we will call this function every time we pass to a new node 
        # this would be a top down method where we check at every ndoe as we travserse down the tree

        # what if root is null and subtree is non empty > return False 
        # what if subtree is null ad root is non empty > return True
        if not subRoot: 
            return True 
        if not root: 
            return False 
        # call the recursive function to check if they are the same 
        if self.sameTree(root, subRoot): 
            return True
        # now we check if the subroot is within the root on the left or the right side 
        return (self.isSubtree(root.left, subRoot) or 
        self.isSubtree(root.right, subRoot))
        
 
    def sameTree(self, root, subRoot): 
        # base cases and edge cases 
        # what if both trees are null 
        if not root and not subRoot: 
            return True 
        if root and subRoot and root.val == subRoot.val: 
            return (self.sameTree(root.left, subRoot.left) and 
            self.sameTree(root.right, subRoot.right))
        return False 

