# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution(object):
    def zigzagLevelOrder(self, root):
        result =[]
        q =deque()
        q.append(root)
        flag =0 
        if root is None:
            return []
        while q:
            n = len(q)
            level =[]
            reversestack =[]
            for i in range(n):
                node =q.popleft()

                if flag ==1:
                    reversestack.append(node.val)
                else :
                    level.append(node.val)
                if node.left :
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            flag = 1-flag
            while reversestack :
                level.append(reversestack.pop())
            result.append(level)

        return result
        