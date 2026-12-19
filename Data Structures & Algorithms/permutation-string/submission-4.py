class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        target = {}
        for ch in s1:
            target[ch] = target.get(ch, 0) + 1
        
        n = len(s1)

        for left in range(len(s2) - n + 1):
            window = {}

            for right in range(left, left + n):
                ch = s2[right]
                window[ch] = window.get(ch, 0) + 1
            
            if window == target:
                return True
        
        return False