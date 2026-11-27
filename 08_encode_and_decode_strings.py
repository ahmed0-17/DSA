class Codec:
    def encode(self, strs: list[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += f"{len(s)}#{s}"
        return encoded


    def decode(self, s: str) -> list[str]:
        result = []
        i = 0
        
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            
            length = int(s[i:j])
            word_start = j + 1
            word_end = word_start + length
            
            result.append(s[word_start:word_end])
            i = word_end
            
        return result



test=Codec()

encode=test.encode(["A##I","Python"])
print(encode)
print(test.decode(encode))