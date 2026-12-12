class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        tracker = []
        for i in range(len(s)):
            if s[i] in tracker:
                f = 0
                while (tracker[f] != s[i]):
                    f += 1
                tracker = tracker[f+1:] + [s[i]]
            else:
                tracker.append(s[i])
                longest = max(longest, len(tracker))
        return max(longest, len(tracker))
        