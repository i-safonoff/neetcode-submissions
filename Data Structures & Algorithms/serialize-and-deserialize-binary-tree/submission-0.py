# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        stack = [root]
        preorder = []
        while stack:
            cur = stack.pop()
            if cur:
                stack.append(cur.right)
                stack.append(cur.left)
            preorder.append(str(cur.val) if cur else 'null')
        
        return ','.join(preorder)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data):
        tokens = data.split(',')
        self.i = 0

        def build():
            tok = tokens[self.i]
            self.i += 1
            if tok == 'null':
                return None
            node = TreeNode(int(tok))
            node.left  = build()   # всё левое поддерево
            node.right = build()   # всё правое поддерево
            return node

        return build()

