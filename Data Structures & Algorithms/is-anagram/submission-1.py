class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #you can create two dictionaries with keys being the letter and values being the number of times they occur. or just delete letters from t as they appear in s
        if len(s) != len(t):
            return False
        s_dict = {}
        for letter in s:
            if letter in s_dict:
                s_dict[letter] = s_dict[letter] + 1 
            else:
                s_dict[letter] = 1
        for t_letter in t:
            if t_letter not in s_dict:
                return False
            else:
                s_dict[t_letter] = s_dict[t_letter] - 1
                if s_dict[t_letter] == 0:
                    del s_dict[t_letter]
        return True
        