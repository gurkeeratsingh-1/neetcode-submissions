# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        depth = 0
        if (root == None):
            return depth
        else:
            depth += 1
        if root.left == None:
            return depth + self.maxDepth(root.right)
        elif root.right == None:
            return depth + self.maxDepth(root.left)
        else:
            return depth + max(self.maxDepth(root.left), self.maxDepth(root.right))



        