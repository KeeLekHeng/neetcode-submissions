class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charSet = set()

        l = 0
        maxLength = 0
        length = 0

        for r in range(len(s)):
            while s[r] in charSet:
                charSet.remove(s[l])
                l += 1
                length -= 1
            charSet.add(s[r])
            length += 1
            maxLength = max(length, maxLength)
        return maxLength

