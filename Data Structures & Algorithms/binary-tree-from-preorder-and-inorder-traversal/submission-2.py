# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idx = {val: i for i, val in enumerate(inorder)}

        self.pre = 0

        def build(l, r):
            if l > r:
                return None
            root_val = preorder[self.pre]
            self.pre += 1

            root = TreeNode(root_val)

            m = idx[root_val]

            root.left = build(l, m - 1)
            root.right = build(m + 1, r)

            return root
        
        return build(0, len(inorder) - 1)


