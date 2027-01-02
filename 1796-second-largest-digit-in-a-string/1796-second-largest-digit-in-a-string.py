class Solution(object):
    def secondHighest(self, s):
        ans = []

        for i in range(len(s)):
            if s[i].isdigit():
                ans.append(int(s[i]))

        b =list(set(ans))
        first =float('-inf')
        second =float('-inf')
        for ch in b:
            if ch>first:
                second =first
                first =ch
            if ch >second and ch!=first:
                second =ch
        if second == float('-inf'):
            return -1
        return second
            
        
        