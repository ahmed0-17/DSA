def is_anagram(s: str, t: str) -> bool:

    if len(s) != len(t):
        return False
    

    char_count = {}
    

    for i in range(len(s)):

        char_s = s[i]
        char_count[char_s] = char_count.get(char_s, 0) + 1
    
        char_t = t[i]
        char_count[char_t] = char_count.get(char_t, 0) - 1
        
    for count in char_count.values():
        if count != 0:
            return False
            
    return True

print(is_anagram("flower","lowfer"))    