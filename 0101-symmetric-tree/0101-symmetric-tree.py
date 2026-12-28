# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution(object):
    def isSymmetric(self, root):
        q =deque()
        q.append((root.left,root.right))
        while q:
            left,right =q.popleft()
            if left is None and right is None:
                continue
            if left is None or right  is  None:
                return False
            if left.val != right.val:
                return False 
            q.append((left.left, right.right))
            q.append((left.right, right.left))
        return True
       
        