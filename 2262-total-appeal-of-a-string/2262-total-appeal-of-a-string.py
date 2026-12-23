class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        ans = 0
        n = len(s)

        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')
            ans += (i - last[idx]) * (n - i)
            last[idx] = i

        return ans