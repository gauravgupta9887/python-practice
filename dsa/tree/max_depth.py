# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def maxDepthRecursive(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        return 1+max(self.maxDepthRecursive(root.left), self.maxDepthRecursive(root.right))


    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        stack = [(root,1)]
        ans = 1

        while stack:
            ele = stack.pop()
            ans = max(ans,ele[1])

            if ele[0].right:
                stack.append([ele[0].right,ele[1]+1])
            if ele[0].left:
                stack.append([ele[0].left, ele[1]+1])

        return ans


if __name__ == "__main__":
    # Build the tree:
    #       3
    #      / \
    #     9  20
    #       /  \
    #      15   7
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20, TreeNode(15), TreeNode(7))

    obj = Solution()

    print("Recursive:", obj.maxDepthRecursive(root))  # Output: 3
    print("Iterative:", obj.maxDepth(root))           # Output: 3

    