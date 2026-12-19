# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root == None:
            return []
        
        queue = deque()

        queue.append((root, 0))
        res = {}
        while queue:
            node, level = queue.popleft()

            if level not in res:
                res[level] = []
            
            res[level].append(node.val)
            if node.left != None:
                queue.append((node.left, level + 1))
            if node.right != None:
                queue.append((node.right, level + 1))
            
        return list(res.values())