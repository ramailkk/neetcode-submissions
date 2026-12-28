class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        for i, num in enumerate(nums):
            x = target - num
            if x in d:
                return [d[x], i]
            else:
                d[num] = i
        return None
            