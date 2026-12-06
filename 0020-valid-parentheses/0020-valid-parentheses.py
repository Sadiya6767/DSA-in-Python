class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stack = []    # temporary stack to store the opening brackets
        dict_brackets = {')' : '(', '}' : '{', ']' : '['}     # map closing bracket to opening brackets


        for ch in s:
            if ch in dict_brackets : 
                if not stack or stack.pop() != dict_brackets[ch]:
                    return False
            else:
                stack.append(ch)

        return not stack