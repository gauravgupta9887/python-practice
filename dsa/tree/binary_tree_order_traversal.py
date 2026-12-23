# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

from collections import deque, defaultdict

class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []
        nodes = deque([(root, 0)])
        ans = defaultdict(list)
        while nodes:
            node, level = nodes.popleft()        # unpacking reads better than node[0], node[1]
            ans[level].append(node.val)
            if node.left:
                nodes.append((node.left, level + 1))
            if node.right:
                nodes.append((node.right, level + 1))
        return list(ans.values())

    def levelOrderApproach2(self, root):
        if not root:
            return []
        q, ans = deque([root]), []
        while q:
            level = []
            for _ in range(len(q)):          # process exactly one level
                node = q.popleft()
                level.append(node.val)
                if node.left:  q.append(node.left)
                if node.right: q.append(node.right)
            ans.append(level)
        return ans