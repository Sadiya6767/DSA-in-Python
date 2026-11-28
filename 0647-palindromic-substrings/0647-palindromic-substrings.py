
class Solution(object):
    def countSubstrings(self, s):

        count = [0]

        def expand(left, right):

            while left >= 0 and right < len(s) and s[left] == s[right]:
                count[0] += 1
                left -= 1
                right += 1

        for i in range(len(s)):
            expand(i, i)       # Odd palindrome
            expand(i, i + 1)   # Even palindrome

        return count[0]
