class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        i0 = 0
        i1 = 0

        for ch in t:
            if i1 < len(s) and s[i1] == ch:
                i1 += 1

            i1 = max(i1, i0 + 1)

            if i0 < len(s) and s[i0] == ch:
                i0 += 1

        return i1 >= len(s)