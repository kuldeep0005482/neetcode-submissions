class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq = {}
        for ch in s:
            temp = freq.get(ch, 0)
            freq[ch] = temp+1
        
        for ch in t:
            temp = freq.get(ch, 0)
            freq[ch] = temp-1

        for values in freq.values():
            if values != 0:
                return False

        
        return True
        