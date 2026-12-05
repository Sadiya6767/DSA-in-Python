
class Solution(object):
    def plusOne(self, digits):

        # Traverse digits from right to left
        for i in range(len(digits) - 1, -1, -1):

            # If current digit is less than 9
            if digits[i] < 9:

                # Simply increment the digit
                digits[i] += 1

                # No carry remains, return the result
                return digits

            # If digit is 9, make it 0
            digits[i] = 0

        # If all digits were 9, add 1 at the beginning
        return [1] + digits
