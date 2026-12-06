class Solution(object):
    def wordPattern(self, pattern, s):
        """
        :type pattern: str
        :type s: str
        :rtype: bool
        """

        words = s.split()  # split the sentances into word list


        if len(pattern) != len(words):
            return False

        char_count = len(set(pattern))
        word_count = len(set(words))
        pair_count = len(set(zip(pattern,words)))


        if char_count == word_count == pair_count:
            return True

        return False


        