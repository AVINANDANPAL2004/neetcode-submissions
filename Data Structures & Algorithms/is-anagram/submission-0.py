class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        for i in range (len(s)):
            a=sorted(s)
            b=sorted(t)
            if a==b:
                return True
            else:
                return False