class Solution:
    def lexSmallest(self, s: str) -> str:
        n = len(s)
        result = s
        for k in range(1, n + 1):
            first_rev = s[:k][::-1] + s[k:]
            last_rev = s[:n-k] + s[n-k:][::-1]
            result = min(result, first_rev, last_rev)
        return result