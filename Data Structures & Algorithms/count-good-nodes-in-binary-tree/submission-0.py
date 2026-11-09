# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0
        res = 0
        def visit(node: TreeNode, max_val):
            nonlocal res
            if max_val <= node.val:
                # good
                res += 1
            max_val = max(max_val, node.val)
            if node.left:
                visit(node.left, max_val)
            if node.right:
                visit(node.right, max_val)
        visit(root, root.val)
        return res
            