# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        cnt = 0
        res = None
        def visit(node):
            nonlocal cnt, res
            if res is not None:
                return res

            if node.left:
                visit(node.left)

            cnt += 1
            if cnt == k:
                res = node.val
                return

            if node.right:
                visit(node.right)
            else: return
            

        visit(root)
        return res