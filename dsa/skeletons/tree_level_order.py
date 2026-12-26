from collections import deque


def level_order(root):
    if not root:
        return []
    que = deque()
    que.append(root)
    ans = []
    while que:
        this_level = []
        for _ in range(len(que)):
            node = que.popleft()
            this_level.append(node.val)
            if node.left:
                que.append(node.left)
            if node.right:
                que.append(node.right)
        ans.append(this_level)

    return ans
            