# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if (p is None and q is None):
            return True
        elif (p is None or q is None or p.val != q.val):
            return False
        else:
            left_tree = self.isSameTree(p.left, q.left)
            right_tree = self.isSameTree(p.right, q.right)
            if (left_tree == False or right_tree == False):
                return False
            else:
                return left_tree and right_tree