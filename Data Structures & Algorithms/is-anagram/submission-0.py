class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        ss = set(list(s))
        ts = set(list(t))

        if len(ss) != len(ts):
            return False

        for i in ss:
            if s.count(i) != t.count(i):
                return False
        return True