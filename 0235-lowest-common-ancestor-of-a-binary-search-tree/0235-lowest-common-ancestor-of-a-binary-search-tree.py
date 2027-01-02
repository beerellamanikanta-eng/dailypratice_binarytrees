class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        curr = root

        while curr:
            value = curr.val

            if p.val < value and q.val < value:
                curr = curr.left

            elif p.val > value and q.val > value:
                curr = curr.right

            else:
                return curr