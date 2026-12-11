class Solution(object):
    def intersection(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        
        nums2.sort()
        result = set()
        
        for num in nums1:
            
            left = 0
            right = len(nums2) - 1
            
            while left <= right:
                
                mid = (left + right) // 2
                
                if nums2[mid] == num:
                    result.add(num)
                    break
                
                elif nums2[mid] < num:
                    left = mid + 1
                
                else:
                    right = mid - 1
        
        return list(result)

        