class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = [0] * 26

        left = 0
        max_freq = 0
        ans = 0

        for right in range(len(s)):
            # Add the new character to the window
            idx = ord(s[right]) - ord('A')
            freq[idx] += 1

            # Highest frequency seen in the window
            max_freq = max(max_freq, freq[idx])

            # Shrink while replacements exceed k
            while (right - left + 1) - max_freq > k:
                left_idx = ord(s[left]) - ord('A')
                freq[left_idx] -= 1
                left += 1

            # Update the longest window
            ans = max(ans, right - left + 1)

        return ans