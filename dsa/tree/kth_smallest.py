# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        stack, node = [], root
        while stack or node:
            while node:                  # walk left, adding each node to the waiting list
                stack.append(node)
                node = node.left
            node = stack.pop()           # the next value in sorted order
            k -= 1
            if k == 0:
                return node.val
            node = node.right            # now explore its right side


if __name__=="__main__":
    root = TreeNode(5)
    root.left = TreeNode(3)
    root.right = TreeNode(6)
    root.left.left = TreeNode(2, TreeNode(1), None)
    root.left.right = TreeNode(4)

    obj = Solution()
    print(obj.kthSmallest(root, 3))