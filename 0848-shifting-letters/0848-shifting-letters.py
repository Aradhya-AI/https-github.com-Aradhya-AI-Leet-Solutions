class Solution:
    def shiftingLetters(self, s: str, shifts: List[int]) -> str:
        total = 0
        res = []

        for i in range(len(s) - 1, -1, -1):
            total = (total + shifts[i]) % 26
            res.append(chr((ord(s[i]) - ord('a') + total) % 26 + ord('a')))

        return ''.join(reversed(res))