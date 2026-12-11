class Solution:
    def isValid(self, s: str) -> bool:
        #i want to use some type of queue or where it can be appended to the end and taken out since it has to be the most recent
        #if we encounter one of the keys, finding its matching value at the end of the queue and returning false if we don't
        valid_key = {")":"(", "]":"[", "}":"{"}
        keyqueue = []
        for paren in s:
            if paren not in valid_key: #if it's one of the opening chars
                keyqueue.append(paren) #append it so its at the end
            else: #it's a closing char, find its opening char
                if len(keyqueue) == 0 and paren in valid_key:
                    return False
                if (keyqueue[-1] != valid_key[paren]): 
                    return False
                keyqueue = keyqueue[:-1]
        return len(keyqueue) == 0

       