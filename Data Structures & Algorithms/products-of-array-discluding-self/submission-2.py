class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = {}
        suffix = {}
        n = len(nums)
        prefix[0] = nums[0]
        suffix[n - 1] = nums[n - 1]
        for i in range(1, n):
            prefix[i] = prefix[i-1] * nums[i]

        for i in range(n-2, -1,-1):
            suffix[i] = suffix[i+1] * nums[i]
        
        result = []
        result.append(suffix[1])
        for i in range(1, n-1):
            result.append(prefix[i-1]*suffix[i+1])
        result.append(prefix[n-2])

        return result
