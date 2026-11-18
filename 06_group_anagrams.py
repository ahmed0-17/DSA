from collections import defaultdict

def group_anagrams(strs: list[str]) -> list[list[str]]:
    anagram_buckets = defaultdict(list)
    
    for word in strs:
        count = [0] * 26
        
        for char in word:
            index = ord(char) - ord('a')
            count[index] += 1
            
        signature = tuple(count)
        anagram_buckets[signature].append(word)
        
    return list(anagram_buckets.values())