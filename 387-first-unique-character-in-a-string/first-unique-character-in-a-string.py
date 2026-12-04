from collections import Counter

class Solution:
    def firstUniqChar(self, s: str) -> int:
    #     for i in s:
    #         if s.count(i) == 1:
    #             return s.index(i)
    #     return -1
        count = Counter(s)
        for i, c in enumerate(s):
            if count[c] == 1:
                return i
        return -1
