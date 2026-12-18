class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        ss1 = ''.join(sorted(s))
        ss2 = ''.join(sorted(t))

        if  ss1 == ss2:
            return True
        return False
        