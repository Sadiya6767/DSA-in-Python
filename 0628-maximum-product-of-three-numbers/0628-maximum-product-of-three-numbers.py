class Solution(object):
    def maximumProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        
        # Sort the array in ascending order
        nums.sort()

        # Product of three largest numbers
        product1 = nums[-1] * nums[-2] * nums[-3]

        # Product of two smallest and one largest
        product2 = nums[0] * nums[1] * nums[-1]

        # Return the maximum product
        return max(product1, product2)
