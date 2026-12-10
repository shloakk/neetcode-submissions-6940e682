class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        buckets = {}
        for word in strs:
            arr = [0] * 26
            for char in word:
                arr[ord(char) - ord('a')] += 1
            
            str_arr = str(arr)
            if str_arr in buckets:
                buckets[str_arr].append(word)
            else:
                buckets[str_arr] = [word]
        
        return list(buckets.values())