class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if (len(s) != len(t)):
            return False
        else:
            s_dict = {}
            for letter in s: 
                s_dict[letter]= 1 + s_dict.get(letter, 0)
            for letter in t:
                if s_dict.get(letter, 0) == 0:
                    return False
                s_dict[letter] -= 1
                if s_dict[letter] == 0:
                    del s_dict[letter]
            
        return len(s_dict) == 0
        
        