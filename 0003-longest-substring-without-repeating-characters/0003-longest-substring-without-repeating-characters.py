
class Solution:
    def lengthOfLongestSubstring(self, s):

        left = 0          # Window ka starting index
        max_length = 0    # Abhi tak ki maximum length
        seen = set()      # Unique characters store karenge

        for right in range(len(s)):  # String ke har character par jayenge

            while s[right] in seen:  # Agar current character pehle se hai

                seen.remove(s[left]) # Left wala character set se remove karo
                left += 1            # Window ko aage badhao

            seen.add(s[right])       # Current character ko set mein add karo

            window_length = right - left + 1  # Current window ki length

            max_length = max(max_length, window_length) # Maximum update karo

        return max_length  # Final maximum length return karo
