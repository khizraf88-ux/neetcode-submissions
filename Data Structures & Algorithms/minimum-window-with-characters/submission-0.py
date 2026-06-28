from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:

        need = Counter(t)
        window = {}

        have = 0
        required = len(need)

        left = 0
        result = ""
        minLen = float("inf")

        for right in range(len(s)):

            ch = s[right]
            window[ch] = window.get(ch, 0) + 1

            if ch in need and window[ch] == need[ch]:
                have += 1

            while have == required:

                if right - left + 1 < minLen:
                    minLen = right - left + 1
                    result = s[left:right + 1]

                window[s[left]] -= 1

                if s[left] in need and window[s[left]] < need[s[left]]:
                    have -= 1

                left += 1

        return result   