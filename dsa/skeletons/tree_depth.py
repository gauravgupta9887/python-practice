def depth(node):
    if not node:                     # empty spot: the "nothing here" answer
        return 0
    left = depth(node.left)          # ask the left child
    right = depth(node.right)        # ask the right child
    return 1 + max(left, right)      # combine, and return what the parent needs