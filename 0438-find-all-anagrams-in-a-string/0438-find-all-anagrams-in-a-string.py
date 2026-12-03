class Solution(object):
    def findAnagrams(self, s, p):

        # If p is longer than s, an anagram cannot exist
        if len(p) > len(s):
            return []

        # Store starting indices of all anagrams
        result = []

        # Create frequency arrays of size 26 for lowercase letters
        p_count = [0] * 26
        s_count = [0] * 26

        # Count character frequencies in p and first window of s
        for i in range(len(p)):

            # Increase frequency of current character in p
            p_count[ord(p[i]) - ord('a')] += 1

            # Increase frequency of current character in s
            s_count[ord(s[i]) - ord('a')] += 1

        # Compare both frequency arrays
        # If equal, index 0 is an anagram
        if p_count == s_count:
            result.append(0)

        # Left pointer represents the starting position of window
        left = 0

        # Right pointer starts from the next character
        # after the first window
        for right in range(len(p), len(s)):

            # Get the new character entering the window
            new_char = s[right]

            # Increase its frequency in the window
            s_count[ord(new_char) - ord('a')] += 1

            # Get the old character leaving the window
            old_char = s[left]

            # Decrease its frequency in the window
            s_count[ord(old_char) - ord('a')] -= 1

            # Move left pointer one step forward
            left += 1

            # Compare current window frequency with p frequency
            if p_count == s_count:

                # Store the starting index of the current window
                result.append(left)

        # Return all starting indices
        return result