class Solution:
    def checkInclusion(self, s1, s2):

        # Step 1: Check string length
        if len(s1) > len(s2):
            return False

        # Step 2: Create frequency arrays
        count1 = [0] * 26
        count2 = [0] * 26

        # Step 3: Count characters of s1
        for ch in s1:
            count1[ord(ch) - ord('a')] += 1

        # Step 4: Define window size
        window = len(s1)

        # Step 5: Count first window of s2
        for i in range(window):
            count2[ord(s2[i]) - ord('a')] += 1

        # Step 6: Compare first window
        if count1 == count2:
            return True

        # Step 7: Slide the window
        for right in range(window, len(s2)):

            new_char = s2[right]
            old_char = s2[right - window]

            # Add new character
            count2[ord(new_char) - ord('a')] += 1

            # Remove old character
            count2[ord(old_char) - ord('a')] -= 1

            # Compare frequencies
            if count1 == count2:
                return True

        return False
