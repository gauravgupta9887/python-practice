# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if not root:
            return None

        root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)

        return root

    def invertTreeIterative(self, root: TreeNode | None) -> TreeNode | None:
        if not root:
            return None

        stack = [root]
        while stack:
            node = stack.pop()
            node.left, node.right = node.right, node.left

            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)

        return root


if __name__ == "__main__":
    from collections import deque

    def build_tree(values: list) -> TreeNode | None:
        """Build a tree from a level-order list (LeetCode style, None = missing node)."""
        if not values or values[0] is None:
            return None
        root = TreeNode(values[0])
        q = deque([root])
        i = 1
        while q and i < len(values):
            node = q.popleft()
            if i < len(values) and values[i] is not None:
                node.left = TreeNode(values[i])
                q.append(node.left)
            i += 1
            if i < len(values) and values[i] is not None:
                node.right = TreeNode(values[i])
                q.append(node.right)
            i += 1
        return root

    def to_list(root: TreeNode | None) -> list:
        """Convert a tree back to a level-order list, trimming trailing Nones."""
        result, q = [], deque([root])
        while q:
            node = q.popleft()
            if node:
                result.append(node.val)
                q.append(node.left)
                q.append(node.right)
            else:
                result.append(None)
        while result and result[-1] is None:
            result.pop()
        return result

    tests = [
        ([4, 2, 7, 1, 3, 6, 9], [4, 7, 2, 9, 6, 3, 1]),
        ([2, 1, 3], [2, 3, 1]),
        ([], []),
        ([1, 2], [1, None, 2]),
    ]

    sol = Solution()
    for values, expected in tests:
        got = to_list(sol.invertTree(build_tree(values)))
        status = "PASS" if got == expected else "FAIL"
        print(f"{status}: input={values} -> output={got}, expected={expected}")

        got = to_list(sol.invertTreeIterative(build_tree(values)))
        status = "PASS" if got == expected else "FAIL"
        print(f"{status}: input={values} -> output={got}, expected={expected}")