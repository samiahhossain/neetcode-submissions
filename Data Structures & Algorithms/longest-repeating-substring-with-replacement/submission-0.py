class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # guided from solution
        count = {}
        l = 0
        maxfreq = 0
        result = 0

        for r in range(len(s)):
            count[s[r]] = 1 + count.get(s[r], 0)    # update the freq of s[r]
            maxfreq = max(maxfreq, count[s[r]])

            #replaceNeeded = (r - l + 1) - maxfreq
            while (r - l + 1) - maxfreq > k:
                # shrink the window from the elft and adjust counts
                count[s[l]] -= 1
                l += 1
            
            result = max(result, r - l + 1)

        return result