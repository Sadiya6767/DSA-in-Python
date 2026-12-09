class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        
        nums.sort()
        
        left = 0
        right = len(nums)
        
        while left < right:
            
            mid = (left + right) // 2
            
            if nums[mid] == mid:
                left = mid + 1
            else:
                right = mid
        
        return left
