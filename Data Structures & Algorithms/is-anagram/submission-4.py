class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hm = {}
        for char in s:
            if char not in hm:
                hm[char] = 1
            else:
                hm[char] += 1
        
        for char in t:
            if char in hm and hm[char]:
                hm[char] -= 1
            else:
                return False
        
        for v in hm.values():
            if v:
                return False
        
        return True
        