# collections se Counter import kar rahe hain taaki words ki ginti (frequency) rakh sakein
from collections import Counter

class Solution:
    def findSubstring(self, s, words):
        # Agar string 's' ya 'words' list khaali hai, toh seedha khaali list return kar do
        if not s or not words:
            return []
        
        # Ek word ki length nikal rahe hain (kyunki saare words barabar length ke hain)
        word_len = len(words[0])
        
        # 'words' list mein total kitne shabd hain, unki ginti store kar rahe hain
        num_words = len(words)
        
        # Target frequency map: har word kitni baar chahiye (e.g., {'foo': 1, 'bar': 1})
        word_count = Counter(words)
        
        # Final valid starting indices store karne ke liye list
        result = []
        
        # 0 se lekar (word_len - 1) tak har possible starting alignment se sliding window chalayenge
        for i in range(word_len):
            
            # Window ka shuruati pointer (left) aur aage badhne wala pointer (right) dono 'i' par set kar rahe hain
            left = i
            right = i
            
            # Current window ke andar kaun-kaun se words aaye hain, unka hisaab rakhne ke liye map
            current_count = Counter()
            
            # Current window mein abhi tak kitne valid words jama ho chuke hain
            words_used = 0
            
            # Jab tak 'right' pointer se ek poora word string 's' ke andar fit ho raha hai, loop chalayenge
            while right + word_len <= len(s):
                
                # 'right' pointer se agla ek word kaat kar nikal rahe hain
                word = s[right:right + word_len]
                
                # 'right' pointer ko ek word aage khiska rahe hain
                right += word_len
                
                # Check kar rahe hain ki kya yeh nikla hua word hamari 'words' list ka hissa hai
                if word in word_count:
                    
                    # Is word ki ginti apni current window mein 1 badha rahe hain
                    current_count[word] += 1
                    
                    # Total valid words ki ginti bhi 1 badha rahe hain
                    words_used += 1
                    
                    # AGAR koi word zaroorat se zyada baar aa gaya (e.g., 1 chahiye tha par 2 ho gaye)
                    while current_count[word] > word_count[word]:
                        
                        # Toh window ko 'left' side se chhota (shrink) karna shuru karenge
                        left_word = s[left:left + word_len]
                        
                        # Left wale word ko current window se hata rahe hain
                        current_count[left_word] -= 1
                        words_used -= 1
                        
                        # 'left' pointer ko ek word aage khiska rahe hain
                        left += word_len
                    
                    # Agar hamari window mein bilkul utne hi valid words jama ho gaye jitne chahiye the
                    if words_used == num_words:
                        
                        # Toh 'left' pointer hi hamara valid starting index hai, isse 'result' mein daal do
                        result.append(left)
                        
                else:
                    # Agar koi aisa word mil gaya jo 'words' list mein hai hi nahi, toh poori window kharab ho gayi
                    # Sab kuch reset karke 'left' ko seedha 'right' ke barabar le aao
                    current_count.clear()
                    words_used = 0
                    left = right
                    
        # Saare offsets check karne ke baad final answer return kar rahe hain
        return result
