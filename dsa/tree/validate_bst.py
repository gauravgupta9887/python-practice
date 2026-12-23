# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:

        self.check = True 
        def solve(node):
            if node is None:
                return float("inf"), -float("inf")

            min_left, max_left = solve(node.left)
            min_right, max_right = solve(node.right)

            if max_left >= node.val or min_right <= node.val:
                self.check = False
            
            return min(min_left, node.val), max(node.val, max_right)


        def is_valid(node, low=float("-inf"), high=float("inf")):
            if node is None:
                return True
            if not (low < node.val < high):
                return False
            return is_valid(node.left, low, node.val) and is_valid(node.right, node.val, high)
        
        solve(root)
        return self.check