
class Solution(object):
    def minWindow(self, s, t):

        # If t is longer than s, answer is impossible
        if len(t) > len(s):
            return ""

        # Dictionary to store frequency of characters in t
        need = {}

        for char in t:
            need[char] = need.get(char, 0) + 1

        # Left pointer of sliding window
        left = 0

        # Total characters still required (including duplicates)
        required = len(t)

        # Starting index of minimum window
        start = 0

        # Initially minimum window length is infinity
        min_length = float("inf")

        # Right pointer expands the window
        for right in range(len(s)):

            # Current character
            char = s[right]

            # Check if character is required
            if char in need:

                # If character is still needed
                if need[char] > 0:
                    required -= 1

                # Decrease character frequency
                need[char] -= 1

            # When all required characters are found
            while required == 0:

                # Update minimum window length
                if right - left + 1 < min_length:
                    min_length = right - left + 1

                    # Store starting index
                    start = left

                # Character at left pointer
                left_char = s[left]

                # Check if left character belongs to t
                if left_char in need:

                    # Add character back to requirement
                    need[left_char] += 1

                    # If character becomes required again
                    if need[left_char] > 0:
                        required += 1

                # Shrink window from left
                left += 1

        # If no valid window was found
        if min_length == float("inf"):
            return ""

        # Return smallest substring
        return s[start:start + min_length]
