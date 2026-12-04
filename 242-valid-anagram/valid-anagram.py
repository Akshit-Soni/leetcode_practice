class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        else:
            for i in range(len(s)):
                if s.count(s[i]) == t.count(s[i]):
                    continue
                else:
                    return False
            return True