class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        m = len(s1)
        n = len(s2)

        s1_count = [0] * 26
        window_count = [0] * 26

        for i in range(m):
            s1_count[ord(s1[i]) - ord('a')] += 1
            window_count[ord(s2[i]) - ord('a')] += 1
        
        if s1_count == window_count:
            return True
        
        for right in range(m, n):
            # Add the new character entering the window
            window_count[ord(s2[right]) - ord('a')] += 1

            # Remove the character leaving the window
            window_count[ord(s2[right - m]) - ord('a')] -= 1

            if s1_count == window_count:
                return True
        
        return False

