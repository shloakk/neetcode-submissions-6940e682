class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        uniques = set()
        uniques_size = 0
        for num in nums:
            uniques.add(num)
            if len(uniques) == uniques_size:
                return True
            uniques_size += 1
        return False