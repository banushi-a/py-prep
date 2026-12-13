class Solution:
    def isPalindrome(self, s: str) -> bool:
        l,r = 0, len(s)-1

        while l < r:
            while not s[l].isalnum():
                if l + 1 >= len(s): 
                    return True
                l += 1
            while not s[r].isalnum() and r >= 0:
                if r - 1 < 0:
                    return True
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1

        return True