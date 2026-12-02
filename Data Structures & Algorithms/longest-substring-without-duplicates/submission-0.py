class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxLen = 0
        letters = set()

        l = 0
        r = len(s) - 1

        for r in range(len(s)):
            while s[r] in letters:
                letters.remove(s[l])
                l += 1
            letters.add(s[r])
            maxLen = max(maxLen, r - l + 1)

        return maxLen