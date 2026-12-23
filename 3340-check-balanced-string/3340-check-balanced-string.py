class Solution(object):
    def isBalanced(self, num):
        n =list(num)
        e=0
        o=0
        for i in range(len(n)):
            if i%2==0:
                e +=int(n[i])
            else:
                o+=int(n[i])
        return e==o
        